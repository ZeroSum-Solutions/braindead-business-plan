#!/bin/bash
# agy PreToolUse hook for the zs_aeo gemini lane (adapted from zs-gemini-proxy, 2026-10-13; moved here
# 2026-11-27). engines.make_agy_home copies it into each call's temp HOME. The lane measures what Gemini
# answers with no retrieval, so every tool is denied, search_web included. `finish` stays allowed: it only
# hands the final text back. Anything that is not exactly one parsable JSON object is denied.
payload=$(cat)
if printf '%s' "$payload" | jq -e -s 'length == 1 and (.[0] | type) == "object" and (.[0].toolCall | type) == "object" and .[0].toolCall.name == "finish"' >/dev/null 2>&1; then
  printf '%s\n' '{"decision":"allow"}'
else
  printf '%s\n' '{"decision":"deny","reason":"Tools are disabled for this lane. Answer from your own knowledge."}'
fi
exit 0
