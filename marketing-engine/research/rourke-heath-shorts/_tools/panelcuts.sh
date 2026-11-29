# usage: panelcuts.sh <pick_dir> <crop_frac_top_height>  -> pick_dir/panel-cuts.json
set -e; pd=$1; fr=$2
ffmpeg -v error -y -i $pd/src/video.mp4 -vf "crop=iw:trunc(ih*$fr/2)*2:0:0" -an -c:v libx264 -crf 18 $pd/panel.mp4
node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs measure cuts $pd/panel.mp4 > $pd/panel-cuts.json 2>$pd/panel-cuts.err
