#!/usr/bin/env bash
# PROPOSAL from MAD-35 (Lauren, 2026-11-28). Target path after G2: /Users/zero-suminc./projects/social-studio/scripts/verify.sh
# Not installed. Only the guard and keyless steps were run (see 03-verification.md, section 4).
#
#   scripts/verify.sh                  fast tier: keyless, no whisper/avconvert/phone. CI calls exactly this line
#                                      (CI first checks out the engine worktree at ENGINE_PIN; xcodebuild needs a macOS runner).
#   scripts/verify.sh --tier mac       fast + engine steps on the fixture clip (needs whisper-cli, avconvert, uv)
#   scripts/verify.sh --tier device    mac + phase0.py + install on the phone (human present)
#   scripts/verify.sh --ticket P1-3    any tier + checks/P1-3.sh, the check the ticket names
#   scripts/verify.sh --selftest       guard + keyless steps only, then stop (used to test this script)
set -euo pipefail

ROOT=${STUDIO_ROOT:-$(cd "$(dirname "$0")/.." && pwd -P)}
ENGINE=${STUDIO_ENGINE_DIR:-/Users/zero-suminc./projects/social-studio-engine}
TIER=fast TICKET="" SELFTEST=0
while [ $# -gt 0 ]; do
  case "$1" in
    --tier) TIER=$2; shift 2 ;;
    --ticket) TICKET=$2; shift 2 ;;
    --selftest) SELFTEST=1; shift ;;
    *) echo "verify: unknown argument $1" >&2; exit 64 ;;
  esac
done
case "$TIER" in fast|mac|device) ;; *) echo "verify: unknown tier $TIER" >&2; exit 64 ;; esac
PY="$ROOT/bridge/.venv/bin/python"   # the bridge's own Python 3.12 venv, never the system python3
step() { printf '\n== %s\n' "$*"; }
fail() { printf 'verify: FAIL: %s\n' "$*" >&2; exit 1; }

# 1. No .env file may exist where a test or build could load it. Only .env.example is allowed.
step "dotenv guard"
bad=$(find "$ROOT" "$ENGINE" -name '.env*' ! -name '.env.example' -not -path '*/.git/*' -not -path '*/node_modules/*' 2>/dev/null || true)
[ -z "$bad" ] || fail "remove these files (names only shown): $bad"
echo "ok: no .env file except .env.example"

# 2. Keyless: unset every env var name the code reads, then run the rest in an allow-listed environment.
step "keyless"
names=$(grep -rhoE "(os\.environ(\.get)?\(|os\.environ\[|os\.getenv\()[\"'][A-Z0-9_]+" --include=*.py \
          "$ROOT/bridge" "$ENGINE/marketing-engine/03-pipelines" 2>/dev/null | sed -E "s/.*[\"']//" | sort -u || true)
swift=$(grep -rhoE 'environment\["[A-Za-z0-9_]+"\]' --include=*.swift "$ROOT/ios" 2>/dev/null | sed -E 's/.*\["//; s/"\]//' | sort -u || true)
count=0
for n in $names $swift; do unset "$n" 2>/dev/null || true; count=$((count + 1)); done
echo "unset $count env var names read by the code"
leak=$(compgen -e | grep -E 'KEY|TOKEN|SECRET|PASSWORD|ANTHROPIC|OPENAI' || true)
[ -z "$leak" ] || echo "note: names still set in the parent shell (values are not printed): $leak"
CLEAN=(env -i PATH="/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin:$HOME/.local/bin" HOME="$HOME" TMPDIR="${TMPDIR:-/tmp}" LANG=en_US.UTF-8 ZS_SCRAPE_NO_FIRECRAWL=1)
[ "$SELFTEST" = 1 ] && { echo "selftest done"; exit 0; }

# 3. Fast tier. Each line is one command; any non-zero exit stops the run.
step "bridge tests"
"${CLEAN[@]}" bash -c "cd '$ROOT/bridge' && $PY -m unittest discover -s tests"
step "wire contract: every BUILD-SPEC example against the bridge (in-process)"
"${CLEAN[@]}" bash -c "cd '$ROOT/bridge' && $PY -m unittest discover -s tests -p 'test_contract*.py'"
step "engine worktree is the pinned commit and its tracked files are clean"
pin=$(cat "$ROOT/ENGINE_PIN")
[ "$(git -C "$ENGINE" rev-parse HEAD)" = "$pin" ] || fail "engine worktree is not at $pin"
# data/*.jsonl is tracked and a trend refresh appends to it on purpose (PLAN.md:136), so it is excluded here.
[ -z "$(git -C "$ENGINE" status --porcelain --untracked-files=no -- . ':(exclude)marketing-engine/data')" ] || fail "tracked engine files changed"
step "engine cut tests (133 tests, about 3 s); the known failures are listed by name and must match exactly"
out=$("${CLEAN[@]}" bash -c "cd '$ENGINE/marketing-engine' && bin/engine test --only pipelines/cut" 2>&1) && rc=0 || rc=$?
got=$(printf '%s\n' "$out" | grep -E '^(FAIL|ERROR):' | sort -u || true)
want=$(sort -u "$ROOT/checks/known-failures.txt")   # now: FAIL: test_intact_pack_verifies (...test_review_fixes...) because assets/ is absent
[ "$got" = "$want" ] || { printf '%s\n' "$out" | tail -25; fail "engine test failures differ from checks/known-failures.txt"; }
echo "ok: engine tests (rc=$rc, failures match the known list)"
step "ios: generate and build for the simulator, unsigned"
"${CLEAN[@]}" bash -c "cd '$ROOT/ios' && xcodegen generate --quiet && xcodebuild build -scheme SocialStudio \
  -destination 'generic/platform=iOS Simulator' -derivedDataPath '${TMPDIR:-/tmp}/ss-dd' CODE_SIGNING_ALLOWED=NO -quiet"

[ "$TIER" = fast ] || {
  step "mac tier: engine steps on the fixture clip"
  fx="$HOME/Library/Application Support/Social Studio/fixtures/sdr60.mov"
  [ -f "$fx" ] || fail "fixture missing: $fx (a skipped check is a failure, not a pass)"
  (cd "$fx/.." && shasum -a 256 -c "$ROOT/checks/fixtures.sha256") || fail "fixture hash differs"
  step "engine doctor (lists every FAIL line; the pins decision is Devin's)"
  "${CLEAN[@]}" bash -c "cd '$ENGINE/marketing-engine' && bin/engine doctor" || fail "engine doctor failed"
  "${CLEAN[@]}" "$PY" "$ROOT/bridge/scripts/phase0.py" --fixture "$fx"   # exits non-zero over its thresholds
}
[ "$TIER" != device ] || {
  step "device tier: phone install and Done-to-playback timing"
  "${CLEAN[@]}" bash "$ROOT/scripts/device_check.sh"
}
[ -z "$TICKET" ] || { step "ticket $TICKET"; "${CLEAN[@]}" bash "$ROOT/checks/$TICKET.sh"; }
printf '\nverify: PASS (tier=%s ticket=%s)\n' "$TIER" "${TICKET:-none}"
