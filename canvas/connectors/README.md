# Canvas reference connectors (ZAB-10 Savee, ZAB-11 Rebrand)

Connection layer for the C2 reference panels (ZAB-23). No UI. Plain Node 20+ ESM, no dependencies.

- `savee.mjs`: `listBoards()`, `boardByName(name)`, `boardSaves(shortId)`.
- `rebrand.mjs`: `searchCases({ industry, query, limit })` returns linked cases.
- `mcp-client.mjs`: MCP over HTTP with OAuth (PKCE). `cli.mjs auth savee|rebrand` signs in; open the printed
  URL in EGO Lite. Tokens go to `~/.config/zs-canvas/` (dir 0700, files 0600, written atomically), never into the repo.
  Savee is requested with read scopes only (`profile:read saves:read boards:read`). Creating a board or saving items
  is a one-off step that needs write scopes and a separate sign-in; the connector itself never writes.
- `cache.mjs`: file cache in `~/.cache/zs-canvas/`, hard cap 24 h per entry, `purgeExpired()` on panel start.
- `connectors.mjs`: entry point for ZAB-23 (`listBoards`, `boardByName`, `boardSaves`, `searchCases`).
- `demo.mjs`: live demonstration. Test: `node --test canvas/connectors` (runs `index.js`, which loads both suites; `node --test canvas/connectors/*.test.mjs` lists each test).

## Binding restrictions (ticket comments, 2026-11-18)
- Links only: IDs, Savee links, source URLs, Rebrand case links, hot-linked preview URLs. No image bytes,
  no write-ups, no catalogue copies, no reference packs.
- Cache 24 h at most. No import into zs-design.
- Savee: only our own boards and saves; public-library search is not exposed. The connector never calls `add_comment` or `remove_save_from_board`.
- Rebrand: live search and our own collections only.
