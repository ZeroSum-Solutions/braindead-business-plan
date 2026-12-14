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
# R7 before the first write: the evidence path must not be inside a git checkout. Resolved first, so a relative
# path or a symlink into a checkout is caught too.
EV="$(python3 -c 'import os, sys; print(os.path.realpath(sys.argv[1]))' "$EV")" || exit 2
(cd "$AEO" && python3 -c 'import sys; from zs_aeo.evidence import _no_git; _no_git(sys.argv[1])' "$EV") \
  || { echo "evidence path refused: $EV" >&2; exit 2; }
mkdir -p "$EV"
LOCK="$EV/.weekly.lock"   # one run at a time; a lock left by a crash is cleared after 6 hours
[ -d "$LOCK" ] && [ -n "$(find "$LOCK" -maxdepth 0 -mmin +360 2>/dev/null)" ] && rmdir "$LOCK"
mkdir "$LOCK" 2>/dev/null || { echo "another weekly run holds $LOCK" >&2; exit 3; }
trap 'rmdir "$LOCK" 2>/dev/null' EXIT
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
      || { echo "$slug $lane: track failed" >&2; rc=1; mv -f "$f" "$f.failed" 2>/dev/null; }   # so a rerun today tries again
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
