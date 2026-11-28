#!/bin/bash
# agy PreToolUse hook for the zs_aeo gemini lane home (adapted from zs-gemini-proxy, 2026-10-13;
# moved here 2026-11-27). The lane measures what Gemini answers with no retrieval, so every tool
# is denied, search_web included. `finish` stays allowed: it only hands the final text back.
# Unparsable payloads are denied.
payload=$(cat)
name=$(printf '%s' "$payload" | jq -r '.toolCall.name // empty' 2>/dev/null)
if [ "$name" = "finish" ]; then
  printf '%s\n' '{"decision":"allow"}'
else
  printf '%s\n' '{"decision":"deny","reason":"Tools are disabled for this lane. Answer from your own knowledge."}'
fi
exit 0
