"""Timing ranges from the 18 reviewed breakdowns (last json block of each breakdowns/<id>/ANALYSIS.md).
Run: python3 scripts/dissection_ranges.py
Groups come from findings/dissection-set.csv. The Terafab repost (7698366238614932766) is the same
edit as the original, so it is left out of every range: 17 distinct edits.
"first turn" = the earliest rehook or beat labelled twist/stakes/open_loop/rehook after 0 s, because
reviewers coded the same line as a rehook in one file and as a beat in another. The three turn types
(stakes/open loop, twist, rehook) are also printed apart, because they are different events.
Format 2: the json fields mix definitions. cuts_per_10s counts in-shot scene swaps in two files and
hard cuts only in the other two, and comment_cta_time_s is the end card in one file and the spoken
ask in another. F2_EVENTS below stores each event apart, hand-copied from the prose of each
ANALYSIS.md (line numbers given). "not coded" means the file does not give that event.
All pass ranges printed here describe 3 to 7 videos. They are descriptions, not thresholds.
"""
import csv, glob, json, os, re, statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
grp = {r["id"]: r["group"] for r in csv.DictReader(open(os.path.join(ROOT, "findings", "dissection-set.csv")))}
REPOST = "7698366238614932766"
NC = None  # not coded
F2_EVENTS = {
    # id: hard cuts/10 s, cuts+swaps/10 s, first hard cut s, first in-shot swap s, method named s,
    #     cta setup s, end card s, spoken keyword s, card keyword, spoken keyword, source lines
    "De_5mQ0R8PE": dict(hard=2.09, swaps=2.46, first_hard=4.04, first_swap=1.5, method=4.0, setup=121.4, card=124.5, spoken=132.0,
                        card_kw="hook", spoken_kw="hooks", src="ANALYSIS.md lines 16, 19, 22, 71-72, 111-112, 118"),
    "DdEPZQSOsx2": dict(hard=1.75, swaps=1.86, first_hard=3.04, first_swap=84.6, method=3.0, setup=NC, card=84.6, spoken=84.0,
                        card_kw="Format", spoken_kw="formats", src="ANALYSIS.md lines 16, 21, 57, 84, 96, 102"),
    "Db-zJhiuXP3": dict(hard=1.78, swaps=1.95, first_hard=4.75, first_swap=12.33, method=5.5, setup=NC, card=NC, spoken=108.5,
                        card_kw=NC, spoken_kw="novelty", src="ANALYSIS.md lines 9, 11, 15-16, 85, 90"),
    "DdJW4CIOK6H": dict(hard=2.35, swaps=2.62, first_hard=3.67, first_swap=8.83, method=4.5, setup=NC, card=NC, spoken=69.9,
                        card_kw=NC, spoken_kw="formats", src="ANALYSIS.md lines 10, 13-14, 63, 71, 76"),
}
V = []
for p in sorted(glob.glob(os.path.join(ROOT, "breakdowns", "*", "ANALYSIS.md"))):
    blocks = re.findall(r"```json\n(.*?)```", open(p).read(), re.S)
    if not blocks:
        continue
    j = json.loads(blocks[-1])
    if j["id"] not in grp or j["id"] == REPOST:
        continue
    d = float(j["duration_s"])
    turns = [float(t) for t, _ in (j.get("rehooks") or []) if float(t) > 0]
    turns += [float(t) for t, lab in (j.get("beats") or []) if float(t) > 0 and re.search(r"twist|stakes|open_loop|rehook", str(lab))]
    turns = sorted(set(round(t, 1) for t in turns))
    merged = []
    for t in turns:                       # merge marks closer than 2 s: one turn, coded twice
        if not merged or t - merged[-1] >= 2.0:
            merged.append(t)
    gaps = [b - a for a, b in zip([0.0] + merged, merged + [d])]
    cta_t = None
    for t, lab in (j.get("beats") or []):
        if str(lab).startswith("cta") and "setup" not in str(lab):   # the ask itself, not the lead-in
            cta_t = float(t)
            break
    ev = F2_EVENTS.get(j["id"])
    if ev:                                # first comment ask = earlier of end card and spoken keyword
        cta_t = min(x for x in (ev["card"], ev["spoken"]) if x is not None)
    def first_of(pat, src):
        ts = [float(t) for t, lab in src if float(t) > 0 and re.search(pat, str(lab))]
        return min(ts) if ts else None
    bt = j.get("beats") or []
    f_stakes, f_twist = first_of(r"stakes|open_loop", bt), first_of(r"twist", bt)
    rh = [float(t) for t, _ in (j.get("rehooks") or []) if float(t) > 0] + [float(t) for t, lab in bt if float(t) > 0 and "rehook" in str(lab)]
    f_rehook = min(rh) if rh else None
    V.append(dict(id=j["id"], g=grp[j["id"]], dur=d, first=merged[0] if merged else None, n_turns=len(merged),
                  max_gap=max(gaps), max_gap_pct=max(gaps) / d * 100, turns=merged,
                  turns_before_40=sum(1 for t in merged if t / d < 0.4),
                  payoff=float(j["payoff_time_pct"]) if j.get("payoff_time_pct") is not None else None,
                  ending=j.get("ending"), cta_pct=cta_t / d * 100 if cta_t else None,
                  cuts=j.get("cuts_per_10s"), med=j.get("median_shot_s"), tfc=j.get("time_to_first_cut_s"),
                  s3=j.get("shots_in_first_3s"), topic=j.get("time_to_topic_clear_s"), wpm=j.get("voice_wpm"),
                  bpm=j.get("music_bpm"), sfx=j.get("sfx_per_10s"), txt=j.get("text_events_per_10s"),
                  nums=j.get("numbers_count"), fmt=j.get("format"), ev=ev,
                  f_stakes=f_stakes, f_twist=f_twist, f_rehook=f_rehook,
                  mean_shot=j.get("mean_shot_s"), tool=j.get("tool_scene_count"), max_shot=j.get("max_shot_s")))


def rng(vals, nd=1):
    vals = [float(v) for v in vals if v is not None]
    if not vals:
        return "n/a"
    return f"{min(vals):.{nd}f}-{max(vals):.{nd}f} (median {statistics.median(vals):.{nd}f}, n={len(vals)})"


F1 = ["organic_hit", "repost_pair_hit", "platform_split", "baseline_median", "paid_control"]
print("Per video (format 1 first). turn times in s; pct = share of runtime.")
print(f"{'id':20s} {'group':16s} {'dur':>6s} {'1st turn':>8s} {'turns':>5s} {'<40%':>4s} {'max gap':>8s} {'payoff%':>7s} {'cta%':>5s} ending")
for v in sorted(V, key=lambda v: (F1.index(v["g"]) if v["g"] in F1 else 9, v["id"])):
    print(f"{v['id']:20s} {v['g']:16s} {v['dur']:6.1f} {v['first'] if v['first'] is not None else float('nan'):8.1f} {v['n_turns']:5d} {v['turns_before_40']:4d}"
          f" {v['max_gap']:5.1f}s {v['max_gap_pct']:2.0f}% {v['payoff'] if v['payoff'] is not None else float('nan'):6.0f} {v['cta_pct'] if v['cta_pct'] else float('nan'):5.1f} {v['ending']}")
print()
def _f(x, nd=1):
    return "not coded" if x is None else f"{x:.{nd}f}"
print("First turn by type, s (stakes or open loop | twist | rehook). The merged 'first turn' above is the earliest of the three.")
for v in sorted(V, key=lambda v: (F1.index(v["g"]) if v["g"] in F1 else 9, v["id"])):
    print(f"  {v['id']:20s} {v['g']:16s} stakes {_f(v['f_stakes']):>9s} | twist {_f(v['f_twist']):>9s} | rehook {_f(v['f_rehook']):>9s} | topic clear {_f(v['topic']):>5s} s")
print()
print("Format 2 events stored apart (hand-copied from each ANALYSIS.md; pct = share of runtime)")
for v in V:
    e = v["ev"]
    if not e:
        continue
    pc = lambda x: "not coded" if x is None else f"{x:.1f} s ({x / v['dur'] * 100:.1f}%)"
    print(f"  {v['id']} {v['g']}: hard cuts {e['hard']:.2f}/10 s; with in-shot swaps {e['swaps']:.2f}/10 s; json cuts_per_10s {v['cuts']} ;"
          f" first hard cut {e['first_hard']:.2f} s; first in-shot swap {e['first_swap']:.2f} s; json time_to_first_cut_s {v['tfc']}")
    print(f"      method named {e['method']:.1f} s; CTA lead-in {pc(e['setup'])}; end card {pc(e['card'])}; spoken keyword {pc(e['spoken'])};"
          f" card keyword {e['card_kw'] or 'not coded'}; spoken keyword {e['spoken_kw']}; card and voice {'DIFFER' if e['card_kw'] and e['card_kw'].lower() != e['spoken_kw'].lower() else 'match' if e['card_kw'] else 'not comparable'}  [{e['src']}]")
print()
sets = [
    ("FORMAT 1 organic hits (5 TikTok + Nolan Short + Terafab original; n=7)", [v for v in V if v["g"] in ("organic_hit", "repost_pair_hit")]),
    ("FORMAT 1 not-hits on TikTok (2 baselines + Neymar edit; n=3)", [v for v in V if v["g"] in ("baseline_median", "platform_split")]),
    ("FORMAT 1 paid controls (n=3)", [v for v in V if v["g"] == "paid_control"]),
    ("FORMAT 2 hits (n=3)", [v for v in V if v["g"] == "format2_hit"]),
    ("FORMAT 2 baseline (n=1)", [v for v in V if v["g"] == "format2_baseline"]),
]
for name, S in sets:
    print(name)
    print("  ids:", ", ".join(v["id"] for v in S))
    print("  duration s          ", rng(v["dur"] for v in S))
    print("  first turn s        ", rng(v["first"] for v in S))
    print("  first turn % runtime", rng(v["first"] / v["dur"] * 100 for v in S if v["first"] is not None))
    print("  turns per video     ", rng((v["n_turns"] for v in S), 0))
    print("  s per turn (dur/n)  ", rng(v["dur"] / v["n_turns"] for v in S if v["n_turns"]))
    print("  turns before 40%    ", rng((v["turns_before_40"] for v in S), 0))
    print("  longest gap w/o turn", rng(v["max_gap"] for v in S), "| as % runtime", rng((v["max_gap_pct"] for v in S), 0))
    print("  payoff % runtime    ", rng((v["payoff"] for v in S), 0))
    print("  first cta ask % runtime", rng((v["cta_pct"] for v in S), 1), "(format 2: earlier of end card and spoken keyword; lead-in lines not counted)")
    if any(v["ev"] for v in S):
        print("  hard cuts per 10 s  ", rng((v["ev"]["hard"] for v in S), 2), "| with in-shot swaps", rng((v["ev"]["swaps"] for v in S), 2))
        print("  first hard cut s    ", rng((v["ev"]["first_hard"] for v in S), 2), "| first in-shot swap", rng((v["ev"]["first_swap"] for v in S), 2))
        print("  method named s      ", rng(v["ev"]["method"] for v in S))
    print("  endings             ", ", ".join(sorted(str(v["ending"]) for v in S)))
    print("  cuts per 10 s (json)", rng((v["cuts"] for v in S), 2), "(format 2: mixed definitions, use the hard-cut line)" if any(v["ev"] for v in S) else "")
    print("  median shot s       ", rng((v["med"] for v in S), 2))
    print("  time to first cut s ", rng((v["tfc"] for v in S), 2), "(json; format 2 mixes swaps and cuts)" if any(v["ev"] for v in S) else "")
    print("  shots in first 3 s  ", rng((v["s3"] for v in S), 0))
    print("  topic clear s       ", rng(v["topic"] for v in S))
    print("  voice wpm           ", rng((v["wpm"] for v in S), 0))
    print("  music bpm (if any)  ", rng((v["bpm"] for v in S), 0), "| no music:", sum(1 for v in S if not v["bpm"]))
    print("  sfx per 10 s        ", rng((v["sfx"] for v in S), 2), "(tool counts disagree up to 2x; unverified)")
    print("  text events per 10 s", rng(v["txt"] for v in S), "(OCR counts, inflated)")
    print("  numbers in script   ", rng((v["nums"] for v in S), 0))
    print()
