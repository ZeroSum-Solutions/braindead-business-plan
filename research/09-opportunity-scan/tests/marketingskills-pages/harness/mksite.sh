#!/usr/bin/env bash
# mksite.sh <page.html> <out_site_dir> : one-page scaffold (page at /, same robots + sitemap for every variant)
set -euo pipefail
page="$1"; out="$2"; rm -rf "$out"; mkdir -p "$out"
cp "$page" "$out/index.html"
printf 'User-Agent: *\nAllow: /\n\nSitemap: https://zs-draft.test/sitemap.xml\n' > "$out/robots.txt"
printf '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://zs-draft.test/</loc></url></urlset>\n' > "$out/sitemap.xml"
