#!/bin/sh
# Receipt: plutil -lint of the nine plists and the loaded state of each job in the user's GUI domain.
# Prints only the launchd facts (state, runs, last exit code, program, schedule). It drops the job's
# variable block so no value of the job's own settings is copied into the receipt.
set -u
here=$(cd "$(dirname "$0")" && pwd -P)
engine=$(cd "$here/../../../.." && pwd -P)
echo "# captured $(date '+%Y-%m-%d %H:%M:%S %Z') from $engine"
echo
echo "## plutil -lint 02-stack/launchd/*.plist"
( cd "$engine" && plutil -lint 02-stack/launchd/*.plist )
echo
echo "## plutil -lint ~/Library/LaunchAgents/com.zs.zab.engine.*.plist"
plutil -lint "$HOME"/Library/LaunchAgents/com.zs.zab.engine.*.plist
for n in brief cut inbox measure intel week aeo digest verify; do
  echo
  echo "## launchctl print gui/$(id -u)/com.zs.zab.engine.$n"
  launchctl print "gui/$(id -u)/com.zs.zab.engine.$n" 2>&1 | awk '
    /^\tenvironment = \{/ {skip=1; print "\t(job variable block omitted from the receipt)"; next}
    skip && /^\t\}/ {skip=0; next}
    skip {next}
    {print}' | grep -E "^com\.zs|state =|path =|program =|runs =|last exit code|run interval|properties|descriptor|calendar|Weekday|Hour|Minute|watch|\{|\}|arguments|bin/engine|^\s+(ops|run|$n)$|exit timeout|working directory|stdout path|stderr path" | head -60
done
