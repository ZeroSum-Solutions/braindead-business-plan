"""C1 (CMD plus HUMAN): intel on real data. Recomputes the outlier rule from the raw scan rows with this check's own median (not the
pipeline's score), counts and types the hooks, signals and keywords, checks every row's source URL and rights note, runs its own planted
outlier and fakes, and waits for a person's approval of the watchlist."""
import json
import re
import statistics
from datetime import datetime, timezone
from urllib.parse import urlparse

from verify import checklib

I = "07-outputs/acceptance-01/intel"
CLASSES = {"question", "number", "contrarian", "reveal", "relatable", "confession", "past-vs-future", "stakes"}   # the rubric's 8 classes
BANNED = re.compile(r"(?:^|\.)(?:tiktok\.com|instagram\.com|instagr\.am)$", re.I)
SRC_OK = re.compile(r"https?://[^/\s]+", re.I)


def host(u):
    try:
        return (urlparse(str(u)).hostname or "").lower().rstrip(".")
    except ValueError:
        return ""


def under(h, *domains):
    return any(h == d or h.endswith("." + d) for d in domains)


def norm_url(u):
    return str(u or "").strip().rstrip("/")


def ts(s):
    d = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def my_tier(post, peers, now):
    """Own copy of the SPEC rule: median of the creator's OTHER uploads, 5+ peers, all 3+ days old, post 3+ days old, zero median unavailable."""
    if (now - ts(post["published"])).total_seconds() / 86400 < 3 or post.get("views") is None:
        return "unavailable", None
    uniq = {norm_url(p["url"]): p for p in peers}.values()        # one peer per upload, however often it was listed
    old = [p for p in uniq if norm_url(p["url"]) != norm_url(post["url"]) and p.get("views") is not None and (now - ts(p["published"])).total_seconds() / 86400 >= 3]
    same = [p for p in old if p.get("format") == post.get("format")]
    pool = same if len(same) >= 5 else old
    if len(pool) < 5:
        return "unavailable", None
    med = statistics.median(p["views"] for p in pool)
    if med <= 0:
        return "unavailable", None
    r = post["views"] / med
    return ("exceptional" if r >= 10 else "notable" if r >= 2 else "none"), r


def run(ctx):
    parts = []
    obs = ctx.jsonl(f"{I}/observations.jsonl")
    by = {}
    for r in obs:
        by.setdefault(r.get("kind"), []).append(r)
    outl, hooks, sigs = by.get("outlier", []), by.get("hook", []), by.get("signal", [])
    kws = by.get("keyword-question", []) + by.get("keyword-aeo", []) + by.get("keyword-rising", [])
    raw_store = ctx.jsonl("data/hooks.jsonl")
    gone = {r.get("supersedes") for r in raw_store if r.get("supersedes")}
    store = [r for r in raw_store if r.get("id") not in gone]           # current rows only: a corrected hook counts once
    foreign = [r for r in store if r.get("origin") not in (None, "", "ours")] + hooks

    def sourced(r):
        return bool(SRC_OK.match(str(r.get("source_url", "")))) and bool(str(r.get("rights_note", "")).strip()) and not BANNED.search(host(r.get("source_url")))
    mined = {r.get("text") for r in foreign if r.get("text") and sourced(r)}
    unsourced = [r.get("id") for r in foreign if not sourced(r)]
    ours = {r.get("text") for r in store if r.get("origin") == "ours"} - mined
    n_out, n_hook, n_sig, n_kw = len({norm_url(r.get("source_url")) for r in outl}), len(mined), len({r["source_url"] for r in sigs}), len({r["term"] for r in kws})
    parts.append(("at least 30 outliers, 100 typed hooks mined from other creators (our own script hooks do not count), 20 signals and 20 keywords", n_out >= 30 and n_hook >= 100 and n_sig >= 20 and n_kw >= 20,
                  f"{n_out} distinct outlier uploads, {n_hook} mined hooks with source and rights ({len(unsourced)} without: {unsourced[:2]}) (+{len(ours)} of our own, not counted; stats counts both = {n_hook + len(ours)}), {n_sig} signals, {n_kw} keywords"))
    types = {r.get("hook_type") for r in hooks} | {r.get("hook_type") for r in store}
    parts.append(("every hook (file and store) is typed into one of the known hook classes, none untyped", None not in types and "" not in types and types <= CLASSES and bool(types), f"types {sorted(t for t in types if t)}"))
    rows = [r for r in obs if r.get("kind") in ("outlier", "hook", "signal", "keyword-question", "keyword-aeo", "keyword-rising", "trend")]
    nosrc = [r.get("id") for r in rows if not re.match(r"https?://[^/\s]+", str(r.get("source_url", ""))) or not str(r.get("rights_note", "")).strip()]
    parts.append(("every observation carries an https source URL and a rights_note", bool(rows) and not nosrc, f"{len(rows)} rows; missing {nosrc[:3]}"))
    hosts = {host(r["source_url"]) for r in rows if r.get("source_url")} | {host(r.get("source_url")) for r in store if r.get("source_url")}
    kinds = {r["kind"].split("-")[0] for r in rows}
    # a web feed counts only when its host was really captured (a feed URL fetched with HTTP 200 in inputs/source-captures.json)
    feeds = {host(c.get("url")) for c in (ctx.json(f"{I}/inputs/source-captures.json", []) or []) if isinstance(c, dict) and c.get("status") == 200}

    def family(h):
        if under(h, "youtube.com", "youtu.be"):
            return "youtube"
        if h == "suggestqueries.google.com":
            return "search-suggest"
        if h in ("hn.algolia.com", "news.ycombinator.com"):
            return "hacker-news"
        if under(h, "zerosumsolutions.com"):
            return None                                                   # our own prompts are not an external source type
        return "web-feed" if h in feeds else None
    fam = {family(host(r.get("source_url"))) for r in rows} - {None}
    parts.append(("three or more external source types (video platform, search suggest, web feeds or HN; anchored hosts, feeds really captured)", len(fam) >= 3, f"{sorted(fam)}; kinds {sorted(kinds)}"))
    banned = sorted(h for h in hosts if BANNED.search(h))
    scan = ctx.jsonl(f"{I}/scan.jsonl")
    ban_scan = [r.get("url") for r in scan if BANNED.search(host(r.get("url")))]
    parts.append(("no TikTok scrape and no private IG scrape: no observation or scan row points at those hosts", not banned and not ban_scan, f"hosts {banned}; scan {ban_scan[:2]}"))
    wl = ctx.json(f"{I}/inputs/watchlist.json", {}) or {}
    wl_ids = {c.get("channel_id") for c in wl.get("creators", []) if isinstance(c, dict) and c.get("channel_id")}
    scan_ids = {r.get("channel_id") for r in scan if r.get("channel_id")}
    covered = wl_ids & scan_ids
    parts.append(("the scan covers at least 20 distinct watchlist creators: 20+ distinct channel IDs on the list that also appear on scan rows", len(covered) >= 20,
                  f"{len(wl_ids)} distinct channel IDs on the list; {len(scan_ids)} scanned; {len(covered)} in both; scanned off-list {len(scan_ids - wl_ids)}"))
    # own recompute of the outlier rule over the raw scan
    now = ts(max(r["published"] for r in scan)) if scan else datetime.now(timezone.utc)
    now = max(now, ts(ctx.json(f"{I}/manifest.json", {}).get("created_at", "2026-11-19T00:00:00Z")))
    peers = {}
    for r in scan:
        peers.setdefault(r.get("channel_id") or r.get("creator"), []).append(r)
    by_url = {norm_url(r.get("url")): r for r in scan}
    mine, bad_rows = {}, []
    for r in scan:
        try:
            mine[norm_url(r.get("url"))] = my_tier(r, peers[r.get("channel_id") or r.get("creator")], now)
        except (KeyError, TypeError, ValueError) as exc:
            bad_rows.append(f"{r.get('video_id')}: {exc}")
    disagree, missing = [], []
    for r in outl:
        s = by_url.get(norm_url(r.get("source_url")))
        if not s or norm_url(s.get("url")) not in mine:
            missing.append(r.get("source_url"))
            continue
        t, ratio = mine[norm_url(s["url"])]
        if t not in ("notable", "exceptional") or t != r.get("tier"):
            disagree.append(f"{s.get('video_id')}:{t}/{r.get('tier')}")
    parts.append(("each recorded outlier is a real scan row and re-scores as the same outlier tier with this check's own median (5+ peers, 3 days old, 2x notable, 10x exceptional)", not missing and not disagree and not bad_rows and bool(outl),
                  f"{len(outl)} outliers; not in scan {missing[:2]}; disagree {disagree[:3]}; unreadable scan rows {bad_rows[:2]}"))
    flagged = {norm_url(u) for u, (t, _) in mine.items() if t in ("notable", "exceptional")} | {norm_url(r.get("url")) for r in scan if r.get("tier") in ("notable", "exceptional")}
    unlisted = flagged - {norm_url(r.get("source_url")) for r in outl}
    parts.append(("every scan row this check or the pipeline tiers notable or exceptional is in observations.jsonl", not unlisted, f"{len(flagged)} flagged; unlisted {len(unlisted)}"))
    # every scan row re-scored: the recorded tier and ratio must match this check's own (age from `published`, not the row's age_days)
    rescore = [f"{r.get('video_id')}:{mine[norm_url(r.get('url'))][0]}/{r.get('tier')}" for r in scan if norm_url(r.get("url")) in mine
               and (mine[norm_url(r.get("url"))][0] != r.get("tier") or (mine[norm_url(r.get("url"))][1] is None) != (r.get("ratio") is None))]
    young = [r.get("video_id") for r in scan if r.get("tier") in ("notable", "exceptional") and (norm_url(r.get("url")) not in mine or (now - ts(r["published"])).total_seconds() / 86400 < 3)]
    parts.append(("every scan row re-scores to its recorded tier; no outlier is younger than 3 days (from published); a zero or thin median reads unavailable, never a number",
                  bool(scan) and not young and not rescore and not bad_rows and all(r.get("ratio") is None for r in scan if r.get("tier") == "unavailable"),
                  f"{len(scan)} rows; young outliers {young[:3]}; tier or ratio disagrees {len(rescore)} {rescore[:3]}"))
    # own planted outlier and fakes
    now2 = ts("2026-11-19T00:00:00Z")

    def post(url, days, views, fmt="long"):
        return {"url": url, "published": (now2 - __import__("datetime").timedelta(days=days)).isoformat(), "views": views, "format": fmt}
    base = [post(f"p{i}", 10 + i, 1000 + 10 * i) for i in range(12)]
    tests = {
        "planted outlier (8x of 12 settled peers)": (my_tier(post("x", 9, 8300), base, now2)[0], "notable"),
        "planted outlier (12x of 12 settled peers)": (my_tier(post("x", 9, 13000), base, now2)[0], "exceptional"),
        "fake: one peer listed 6 times": (my_tier(post("x", 9, 8000), [base[0]] * 6, now2)[0], "unavailable"),
        "fake: 2 days old": (my_tier(post("x", 2, 500000), base, now2)[0], "unavailable"),
        "fake: 3 peers": (my_tier(post("x", 9, 8000), base[:3], now2)[0], "unavailable"),
        "fake: zero median": (my_tier(post("x", 9, 8000), [post(f"z{i}", 10 + i, 0) for i in range(8)], now2)[0], "unavailable"),
        "fake: steady 1.5x": (my_tier(post("x", 9, 1600), base, now2)[0], "none"),
    }
    badt = [k for k, (g, w) in tests.items() if g != w]
    parts.append(("own planted test: an 8x outlier reads notable, a 12x exceptional, and five fakes (too young, thin history, one peer repeated, zero median, steady) are not outliers", not badt, f"wrong {badt}"))
    tmp = checklib.tempdir("verify-c1-")
    try:
        vp = ctx.engine("intel", "verify-planted", "--out", str(tmp / "planted-test.json"), cache=False)
        try:
            pt = json.loads((tmp / "planted-test.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            pt = {}
    finally:
        checklib.rmtree(tmp)
    cases = pt.get("cases") or []
    parts.append(("engine intel verify-planted (into a temp file) exits 0; its JSON shows the planted outlier found and every fake rejected",
                  vp.ok and pt.get("all_pass") is True and pt.get("planted_outlier_found") is True and bool(cases) and all(c.get("pass") is True for c in cases)
                  and pt.get("fakes_total", 0) >= 1 and pt.get("fakes_rejected") == pt.get("fakes_total"),
                  f"exit {vp.rc}; found {pt.get('planted_outlier_found')}; fakes {pt.get('fakes_rejected')}/{pt.get('fakes_total')}; {sum(bool(c.get('pass')) for c in cases)}/{len(cases)} cases pass"))
    st = ctx.engine("intel", "stats")
    parts.append(("engine intel stats reports missing_source_or_rights 0 on every table", st.ok and "missing_source_or_rights\": 0" in st.out and not re.search(r"missing_source_or_rights\": [1-9]", st.out), st.out.strip().splitlines()[0][:120] if st.out.strip() else "no output"))
    parts.append(checklib.manifest_part(ctx, I, "intel manifest.json: every listed input and output re-hashes", min_outputs=3))
    parts.append(checklib.tests_part(ctx, "engine test --only intel (rules, runner, planted, approval, judge)", "intel", min_tests=30))
    # human: the watchlist
    # a status field or a bare ledger row proves nothing: re-read the card thread on Slack and require an allow-listed person's
    # `approve <digest>` whose digest is this exact list (handle, channel id) and whose request names the same channel IDs
    why = "no watchlist approval request (data/watchlist-approval-request.json)"
    req = ctx.json("data/watchlist-approval-request.json", {}) or {}
    try:
        from intel import approval as wl_approval
        from gate import identity
        ents = [c for c in wl.get("creators", []) if isinstance(c, dict) and c.get("handle") and c.get("channel_id")]
        digest = wl_approval.list_digest(ents) if ents else None
        if req and digest and req.get("digest") == digest and sorted(req.get("channel_ids") or []) == sorted(wl_ids) and len(wl_ids) >= 20:
            found, why = wl_approval.find_approval(req, identity.load(ctx.root))
        elif req:
            found, why = None, f"the request digest {req.get('digest')} does not bind the current watchlist (digest {digest})"
        else:
            found = None
    except Exception as exc:                                           # fail closed: an unreadable thread is not an approval
        found, why = None, f"could not verify the approval: {type(exc).__name__}: {exc}"
    pending = [] if found else [f"a person approves the {len(wl_ids)}-creator watchlist (the rubric needs 20 or more): reply `approve <digest>` in the Slack #agent-inbox thread of the watchlist card (intel/c1-waiting.json names the digest); now: {why}"]
    return checklib.human(ctx, parts, pending_extra=pending, external=bool(found), who="Devin, Alex or Meagan")
