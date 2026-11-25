#!/bin/sh
# Receipt: what is pinned, its licence, and whether auto-update can be turned off.
set -u
src=/Users/zero-suminc./projects/tools/third-party/OpenMausBot
here=$(cd "$(dirname "$0")" && pwd -P)
out="$here/receipts/f-pinned-head-licence-update.txt"
{
echo "# Receipt (f): pinned head, licence, auto-update; captured $(date '+%Y-%m-%d %H:%M:%S %Z')"
echo
echo '$ git -C OpenMausBot rev-parse HEAD'; git -C "$src" rev-parse HEAD
echo '$ git -C OpenMausBot status --short | wc -l   (0 = clean tree at the pin)'; git -C "$src" status --short | wc -l
echo '$ grep version package.json'; grep -m1 '"version"' "$src/package.json"
echo '$ grep license package.json'; grep -m1 '"license"' "$src/package.json"
echo '$ head -4 LICENSE'; head -4 "$src/LICENSE"
echo
echo '--- auto-update ---'
echo '$ grep -n "cannot replace itself" server/update-check.ts'; grep -n "cannot replace itself" "$src/server/update-check.ts"
echo '$ grep -rln "electron-updater" --include=*.json --include=*.ts . (outside node_modules)'
(cd "$src" && grep -rln "electron-updater" --include=package.json --include=*.ts --exclude-dir=node_modules . | head -5)
echo
echo 'Reading: the pilot runs from source (node server/openmausbot.ts serve). A source or git install has no self-updater: the server'
echo 'only reports whether a newer version exists (update-check.ts). The Electron desktop app bundles electron-updater with no off switch'
echo 'found, so the pilot never installs the desktop app. Result: auto-update is not running, and cannot start, in the pilot as built.'
echo 'The pilot also sets OMB_UPDATE_CHANNEL=stable and never runs `git pull` on the pinned checkout.'
echo
echo '--- engine updater (Settings can install or update the claude CLI) ---'
echo '$ grep -n "isAppInstalledClaude" server/claude-update.ts | head -3'; grep -n "isAppInstalledClaude" "$src/server/claude-update.ts" | head -3
echo '$ sed -n 19,20p server/engine-install.ts   (enginesPrefix = <data dir>/engines)'; sed -n 19,20p "$src/server/engine-install.ts"
echo "\$ ls <pilot data dir>/engines"; ls "$HOME/.local/state/zs-agent-business/openmausbot-pilot/data/engines" 2>&1 | head -2
echo 'Reading: the updater acts only on a claude copy the app installed under <data dir>/engines. That directory does not exist in the pilot'
echo '(pilot.py check fails if it appears), and the pilot runs the user-installed claude through claude_capped.py. Nothing updates itself.'
} > "$out" 2>&1
cat "$out"
