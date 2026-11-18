#!/bin/zsh
# Log a meeting decision on a ZAB ticket and in meeting/decisions.md.
# Usage: plane/decide.sh ZAB-1 "We pick X because Y. Rejected: Z."
set -e
[[ $# -eq 2 ]] || { echo "usage: $0 ZAB-n \"decision text\"" >&2; exit 2; }
root=${0:A:h:h}
~/bin/zs-plane comment "$1" "DECISION ($(date +%F)): $2"
printf -- "- %s %s: %s\n" "$(date '+%F %H:%M')" "$1" "$2" >> "$root/meeting/decisions.md"
echo "logged on $1"
