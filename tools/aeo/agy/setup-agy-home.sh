#!/bin/bash
# Builds the minimal agy HOME for the zs_aeo gemini lane (2026-11-27).
# Adapted from zs-gemini-proxy/scripts/setup-agy-home.sh after the :11458 proxy was retired.
#
# The lane is text-only, so the home keeps only what agy needs to sign in, plus one
# PreToolUse hook that denies every tool (search_web included; only `finish` passes). No MCP servers,
# no plugins, no ~/.agents skills, no AGENTS.md. agy keeps its login in the macOS
# login keychain, so the home links ~/Library/Keychains and nothing else from ~/Library.
# Idempotent. Usage: agy/setup-agy-home.sh [home]   (default ~/.config/zs-aeo/agy-home)
set -euo pipefail

REAL=$HOME/.gemini
H=${1:-$HOME/.config/zs-aeo/agy-home}
case "$H" in /*) ;; *) H="$PWD/$H" ;; esac

[ -f "$REAL/config/config.json" ] || { echo "missing $REAL/config/config.json; sign in to agy first" >&2; exit 1; }
DENY="$(cd "$(dirname "$0")" && pwd)/agy-deny-local-tools.sh"
[ -x "$DENY" ] || { echo "missing $DENY" >&2; exit 1; }

umask 077
mkdir -p "$H"
chmod 700 "$H"
# Never write through a link: a linked dir here could point at the real ~/.gemini.
for d in "$H/.gemini" "$H/.gemini/config" "$H/.gemini/antigravity-cli" "$H/work" "$H/Library"; do
  if [ -L "$d" ]; then echo "refusing: $d is a symlink" >&2; exit 1; fi
  mkdir -p "$d"
done
if [ "$(cd "$H/.gemini" && pwd -P)" = "$(cd "$REAL" && pwd -P)" ]; then
  echo "refusing: $H/.gemini is the real agy config" >&2
  exit 1
fi

# The workspace must be empty on every run: a file left in it is something a prompt could ask about.
find "$H/work" -mindepth 1 -delete
# No user skills or agent customizations in this home.
rm -rf "$H/.agents" "$H/.gemini/antigravity-cli/skills" "$H/AGENTS.md" "$H/GEMINI.md"

STAGE=$(mktemp -d "$H/.stage.XXXXXX")
trap 'rm -rf "$STAGE"' EXIT
jq '{plugins: {}, userSettings: .userSettings}' "$REAL/config/config.json" > "$STAGE/config.json"
jq -n --arg cmd "$DENY" \
  '{"zs-aeo-deny-local-tools": {PreToolUse: [{matcher: ".*", hooks: [{type: "command", command: $cmd, timeout: 10}]}]}}' \
  > "$STAGE/hooks.json"
echo '{"mcpServers":{}}' > "$STAGE/mcp_config.json"
jq --arg w "$H/work" '{trustedWorkspaces: [$w]}' "$REAL/antigravity-cli/settings.json" > "$STAGE/settings.json"

mv -f "$STAGE/config.json" "$STAGE/hooks.json" "$STAGE/mcp_config.json" "$H/.gemini/config/"
mv -f "$STAGE/settings.json" "$H/.gemini/antigravity-cli/settings.json"
ln -sfn "$HOME/Library/Keychains" "$H/Library/Keychains"

echo "agy home ready: $H"
