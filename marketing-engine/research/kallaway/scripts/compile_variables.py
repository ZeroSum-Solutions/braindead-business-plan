"""Compile findings/variables.csv from the last ```json block in each breakdowns/*/ANALYSIS.md.

Outcome columns:
  x_median        TikTok: views / organic median of the post's era (scripts/catalogue_lib.py: organic
                  posts at least 14 days old; eras A <=2023, B 2024-25, C 2026). Shorts: the x_median
                  column of accounts/yt-shorts-ranked.csv (all-post median; no class or era data).
                  Instagram @kallawaymarketing: views / account median of reels with views.
  x_median_basis  which of the three denominators the row uses.
  x_all_median    TikTok only: the old value, views / one all-post median, kept for comparison.
Face-time columns:
  talking_head_share     as written in each json block. NOT one definition: FRAMEWORK.md line 148 says
                         "share of duration with Kallaway on camera", but 8 files stored the full-frame
                         share instead. Do not compare this column across rows.
  full_frame_face_share  share of runtime where the host fills the frame.
  host_visible_share     share of runtime where the host is on screen at any size: full frame, split
                         half, speaker card or picture-in-picture circle.
  face_share_note        source line, and any conflict inside the source file.
  The last three are hand-copied from the prose of each ANALYSIS.md (FACE below).
"""
import csv, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from catalogue_lib import load_tiktok

ROOT = Path(__file__).resolve().parent.parent
# id: (full_frame_face_share, host_visible_share, note)
FACE = {
    "7243957380323478830": (0.33, 1.0, "lines 44, 103"),
    "7259928144126283050": (0.30, 1.0, "lines 18-19"),
    "7420442236481047850": (0.20, 1.0, "lines 18-19"),
    "7428977458147249450": (0.173, 1.0, "line 41: split 77.1% + full 17.3% + PiP 5.6% = 100%; the same line says 'about 94%'"),
    "7470255441038134571": (0.18, 0.97, "line 16"),
    "7513943703199681823": (0.32, 0.95, "line 16"),
    "7645299083573267742": (0.15, 1.0, "lines 32-33"),
    "7676104609177423134": (0.215, 0.82, "line 22: split 51% + full 21% + PiP 10% = 82%; lines 22 and 62 say 'visible 72%' (PiP left out)"),
    "7686279705795841310": (0.22, 1.0, "lines 35-36"),
    "7690630566726618399": (0.26, 0.75, "line 20"),
    "7695757032971914527": (0.14, 1.0, "line 16: split 64% + face circle 22% + full 14%; the file says 'fully visible 78%' (circle left out)"),
    "7698366238614932766": (0.215, 0.82, "same edit as 7676104609177423134"),
    "Db-zJhiuXP3": (0.268, 1.0, "line 17"),
    "DdEPZQSOsx2": (0.299, 1.0, "line 22"),
    "DdJW4CIOK6H": (0.286, 1.0, "line 15"),
    "De_5mQ0R8PE": (0.277, 1.0, "line 23"),
    "R1bn__sNAaM": (0.27, 0.90, "line 23"),
    "cvR3mWP-4z0": (0.38, 1.0, "line 23"),
}
groups = {r["id"]: r["group"] for r in csv.DictReader(open(ROOT / "findings/dissection-set.csv"))}
SKIP = {"beats", "rehooks", "scene_types", "hook_text_overlay", "caption_style"}
FIRST = ["id", "group", "format"]
rows, errors = [], []
for p in sorted(ROOT.glob("breakdowns/*/ANALYSIS.md")):
    if p.parent.name.startswith("_"):
        continue
    blocks = re.findall(r"```json\s*(\{.*?\})\s*```", p.read_text(), re.S)
    if not blocks:
        errors.append(f"{p}: no json block"); continue
    try:
        d = json.loads(blocks[-1])
    except json.JSONDecodeError as e:
        errors.append(f"{p}: {e}"); continue
    vid = str(d.get("id", p.parent.name))
    row = {"id": vid, "group": groups.get(vid, groups.get(p.parent.name, "")),
           "format": d.get("format", "format1")}
    for k, v in d.items():
        if k in SKIP or k == "id":
            continue
        row[k] = json.dumps(v) if isinstance(v, (list, dict)) else v
    row["rehooks_n"] = len(d.get("rehooks") or [])
    row["beats_n"] = len(d.get("beats") or [])
    rows.append(row)
# Outcome join: views, platform median multiple, share rate, era.
def load(path, key="id"):
    f = ROOT / path
    return {r[key]: r for r in csv.DictReader(open(f))} if f.exists() else {}
plat = {r["id"]: r["platform"] for r in csv.DictReader(open(ROOT / "findings/dissection-set.csv"))}
src = {**load("accounts/tiktok-ranked.csv"), **load("accounts/yt-shorts-ranked.csv"),
       **load("accounts/instagram-kallawaymarketing.csv")}
def num(x):
    try: return float(x)
    except (TypeError, ValueError): return None
import statistics
ig = load("accounts/instagram-kallawaymarketing.csv")
ig_median = statistics.median(num(x["views"]) for x in ig.values() if num(x["views"])) if ig else None
for k, x in ig.items():  # Instagram has no share counts: x_median from views only.
    if ig_median and num(x["views"]): src[k]["x_median"] = round(num(x["views"]) / ig_median, 1)
tk = {r["id"]: r for r in load_tiktok()[0]}
for r in rows:
    o = src.get(r["id"], {}); v, sh = num(o.get("views")), num(o.get("shares"))
    r["platform"] = plat.get(r["id"], "")
    r["views"] = o.get("views", "")
    r["x_median"] = o.get("x_median", "")
    r["x_all_median"] = ""
    r["x_median_basis"] = "instagram account median" if r["id"] in ig else "shorts all-post median (csv)"
    if r["id"] in tk:
        r["x_all_median"] = o.get("x_median", "")
        r["x_median"] = round(tk[r["id"]]["x_era"], 1)
        r["x_median_basis"] = "tiktok organic era median"
    ff, hv, note = FACE.get(r["id"], ("", "", "not coded"))
    r["full_frame_face_share"], r["host_visible_share"], r["face_share_note"] = ff, hv, note
    r["share_rate_pct"] = round(100 * sh / v, 3) if v and sh is not None else ""
    d = o.get("date", "") or ""
    r["era"] = ("A" if d[:4] in ("2022", "2023") else "B" if d[:4] in ("2024", "2025") else "C" if d[:4] == "2026" else "") if r["platform"] == "tiktok" else ""
    # Normalise free-text vocabularies written by different review agents.
    if str(r.get("layout", "")).startswith("mixed"): r["layout"] = "mixed"
    if str(r.get("ending", "")).startswith("hard_stop"): r["ending"] = "hard_stop"
    c = str(r.get("cta", "")).lower()
    r["cta_class"] = ("none" if c in ("", "none") else "comment_keyword" if "comment keyword" in c
                      else "brand_imperative" if "brand" in c else "comment_or_soft")
FIRST = ["id", "group", "platform", "format", "era", "views", "x_median", "x_median_basis", "x_all_median", "share_rate_pct"]
keys = FIRST + sorted({k for r in rows for k in r} - set(FIRST))
with open(ROOT / "findings/variables.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
print(f"{len(rows)} rows, {len(keys)} columns")
for e in errors: print("ERR", e, file=sys.stderr)
