# Decisions

Use pinned Docker self-host plus a loopback-only, fixed-route relay. Disable analytics and keep credentials in Vault/Executor encrypted accounts. Enforce read-only scope at relay, app approval, and MCP connection layers. Keep direct MCP as the default for these two simple searches because measured gateway discovery/probing overhead outweighed output filtering. Keep the explicit pilot config available for larger later tasks.
