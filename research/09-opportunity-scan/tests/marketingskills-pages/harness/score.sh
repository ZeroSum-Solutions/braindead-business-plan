#!/usr/bin/env bash
# score.sh <label> <page.html> : aeo.js check (JSON) + page_check.py for one page. Output to ../scores/<label>.*
set -euo pipefail
H="$(cd "$(dirname "$0")" && pwd)"; label="$1"; page="$2"
mkdir -p "$H/../scores" "$H/../work/sites"
site="$H/../work/sites/$label"; "$H/mksite.sh" "$page" "$site"
AEO_SITE_DIR="$site" NODE_OPTIONS="--require $H/fetch-patch.cjs" npx --yes aeo.js@0.0.16 check https://zs-draft.test/ > "$H/../scores/$label.aeo.txt" 2>&1 || true
AEO_SITE_DIR="$site" NODE_OPTIONS="--require $H/fetch-patch.cjs" npx --yes aeo.js@0.0.16 check https://zs-draft.test/ --json > "$H/../scores/$label.aeo.json" 2>/dev/null || true
python3 -I "$H/page_check.py" "$site/index.html" > "$H/../scores/$label.page.json"
python3 -I - "$label" "$H/../scores" <<'P'
import json,sys,re
l,d=sys.argv[1:3]
t=open(f"{d}/{l}.aeo.txt").read()
m=re.search(r"GEO Readiness Score for .*?: (\d+)/100",t)
pc=json.load(open(f"{d}/{l}.page.json"))
print(l, "aeo.js:", m.group(1) if m else "ERR", "| page_check:", json.dumps({k:pc[k] for k in ("ld_types","has_faqpage","has_logo","has_sameas","has_breadcrumb","question_headings_n","answer_blocks_40_60w","answer_blocks_total","images_without_alt","has_date","has_canonical","title_len","desc_len","words")}))
P
