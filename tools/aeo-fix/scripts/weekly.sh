#!/bin/bash
# Weekly AI-visibility run for our own sites (ZAB-131). Usage: weekly.sh <slug>... (default: braindead zerosumsolutions)
#
# Per slug: track the prompts on the lanes this machine has (claude, claude_web), then write the weekly report from
# every tracking run so far. Output goes to the evidence store, never into git (R7):
#   $ZS_AEO_EVIDENCE/clients/<slug>/runs/<date>/track-<lane>-<date>.json and measure-<date>.md
# History also comes from the committed runs in tools/aeo/runs (zerosumsolutions: the top level; others: runs/<slug>).
# CSV exports dropped in clients/<slug>/inputs/ join the report when their file name carries the period's end date:
#   search-google-YYYY-MM-DD.csv, search-bing-YYYY-MM-DD.csv, referrals-YYYY-MM-DD.csv
# The Google AI Mode capture (EGO Lite) and the ChatGPT and Gemini lanes run on the Studio (SS-005, SS-045);
# their track files are picked up here once copied into the slug's runs folder.
set -u
HERE="$(cd "$(dirname "$0")/.." && pwd)"
AEO="$HERE/../aeo"
EV="${ZS_AEO_EVIDENCE:-$HOME/zs-evidence/aeo}"
DAY="$(date +%F)"
LANES="${ZS_WEEKLY_LANES:-claude claude_web}"
[ $# -eq 0 ] && set -- braindead zerosumsolutions
rc=0
for slug in "$@"; do
  case "$slug" in *[!a-z0-9-]*|"") echo "bad slug: $slug" >&2; rc=1; continue ;; esac
  brand="$AEO/configs/$slug.json"; prompts="$AEO/configs/prompts-$slug.json"
  if [ ! -f "$brand" ] || [ ! -f "$prompts" ]; then echo "$slug: no configs/$slug.json or prompts-$slug.json" >&2; rc=1; continue; fi
  out="$EV/clients/$slug/runs/$DAY"; mkdir -p "$out" "$EV/clients/$slug/inputs"
  for lane in $LANES; do
    f="$out/track-$lane-$DAY.json"
    [ -s "$f" ] && { echo "$slug $lane: already ran today"; continue; }
    (cd "$AEO" && python3 -m zs_aeo --brand "$brand" track --prompts "$prompts" --lanes "$lane" --workers 2 --out "$f") \
      || { echo "$slug $lane: track failed" >&2; rc=1; }
  done
  hist="$AEO/runs/$slug"; [ "$slug" = zerosumsolutions ] && hist="$AEO/runs"
  args=()
  for t in "$EV/clients/$slug"/runs/*/track-*.json "$hist"/track-*.json; do [ -s "$t" ] && args+=(--track "$t"); done
  for c in "$EV/clients/$slug"/inputs/search-*-????-??-??.csv; do
    [ -s "$c" ] || continue; n="$(basename "$c" .csv)"; n="${n#search-}"; n="${n%-????-??-??}"
    case "$n" in bing) n="Bing Webmaster" ;; *) n="Google Search Console" ;; esac
    args+=(--search "$n=$c")
  done
  for c in "$EV/clients/$slug"/inputs/referrals-????-??-??.csv; do [ -s "$c" ] && args+=(--referrals "$c"); done
  facts="$EV/clients/$slug/config/facts.json"; [ -s "$facts" ] && args+=(--facts "$facts")
  [ ${#args[@]} -gt 0 ] || { echo "$slug: no tracking runs" >&2; rc=1; continue; }
  (cd "$HERE" && python3 -m zs_aeo_fix measure "${args[@]}" --out "$out/measure-$DAY.md") \
    && echo "$slug: report $out/measure-$DAY.md" || { echo "$slug: measure failed" >&2; rc=1; }
done
exit $rc
