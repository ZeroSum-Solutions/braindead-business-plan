#!/bin/sh
# Receipt: the alert path works inside launchd (its PATH, no terminal). A throwaway job outside the nine
# runs `bin/engine ops alert-test` once, writes to its own log, and is removed again.
set -u
here=$(cd "$(dirname "$0")" && pwd -P)
engine=$(cd "$here/../../../.." && pwd -P)
label=com.zs.zab.engine.alerttest-tmp
plist="$HOME/Library/LaunchAgents/$label.plist"
log="$HOME/Library/Logs/zs-agent-business/ops/alerttest-tmp.log"
rm -f "$log"
cat > "$plist" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>Label</key><string>$label</string>
<key>ProgramArguments</key><array><string>$engine/bin/engine</string><string>ops</string><string>alert-test</string></array>
<key>WorkingDirectory</key><string>$engine</string>
<key>EnvironmentVariables</key><dict>
<key>PATH</key><string>$HOME/.local/bin:$HOME/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin</string>
<key>HOME</key><string>$HOME</string><key>ZS_ENGINE_ROOT</key><string>$engine</string></dict>
<key>RunAtLoad</key><true/>
<key>StandardOutPath</key><string>$log</string><key>StandardErrorPath</key><string>$log</string>
</dict></plist>
EOF
echo "# captured $(date '+%Y-%m-%d %H:%M:%S %Z')"
plutil -lint "$plist"
launchctl bootstrap "gui/$(id -u)" "$plist"; echo "bootstrap exit=$?"
i=0; while [ $i -lt 40 ] && ! grep -q '"sent"' "$log" 2>/dev/null; do sleep 1; i=$((i+1)); done
echo "waited ${i}s; job output under launchd:"
cat "$log"
launchctl bootout "gui/$(id -u)/$label"; echo "bootout exit=$?"
rm -f "$plist"
