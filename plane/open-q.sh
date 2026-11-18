#!/bin/zsh
# File a new open question from the meeting as a ZAB ticket.
# Usage: plane/open-q.sh "Question text" ["optional detail"]
set -e
[[ $# -ge 1 ]] || { echo "usage: $0 \"question\" [detail]" >&2; exit 2; }
~/bin/zs-plane new "$1" --project ZAB --human --priority high --desc "${2:-Open question from the $(date +%F) meeting. Needs a decision.}"
