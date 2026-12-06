# Canvas app (C1: the board)

The first slice of the ZS canvas (ZAB-22): a client-only board where each artboard is a frame.
Click a frame to see it live; every other frame shows a static snapshot. Later slices add panels,
the flow view and the runtime through the mount points below, without editing the shell.

## Run it

```sh
cd canvas/app
npm ci
npm run dev        # http://localhost:5173, seeds the demo project into an empty browser store
npm run typecheck  # tsc --noEmit over src, tests, build and vite.config.ts
npm test           # vitest, runs once
npm run build      # dist/
```

Node 24.22.3 exactly (`engines` in package.json; CI reads the same field).
Package manager: npm, because Node ships it and CI needs only `actions/setup-node` with its npm
cache and `npm ci` against the committed `package-lock.json` (no extra setup action).

## Stack

Vite 8, React 19, TypeScript 7 (strict, `noUncheckedIndexedAccess`), Vitest 5 with jsdom and
Testing Library, `@excalidraw/excalidraw` 0.18 for the board. No server: there is no
`canvas/app/server/`, and the app makes no network calls.

## Layout

| Path | What it holds |
|---|---|
| `src/core/` | Shared project types (`types.ts`), the validator `parseProject` (`parse.ts`), `ProjectStore` and its adapters |
| `src/app/` | The shell: toolbar, panels, views, empty and error states, the mount-point registry, the session that saves |
| `src/board/` | The Excalidraw board (`Board.tsx`), pure scene logic (`scene.ts`), its registration (`register.tsx`) |
| `src/preview/` | HTML sanitiser, snapshot images, the live preview iframe |
| `build/` | Build-time code used by `vite.config.ts` |
| `tests/` | Vitest suites, the Excalidraw test double (`tests/mocks/`), the demo fixture |

## Core types

`src/core/types.ts` is the contract every slice reads (`schema: "zs.canvas.project/1"`).
Change it append-only: add optional fields or new types; never rename, retype or remove a field.
A breaking change needs a new schema string and a migration. `parseProject(unknown)` validates
any outside data (storage, files, connectors) and returns a clean copy or throws
`ProjectParseError` with the path of the first problem.

## Store

`ProjectStore` (`src/core/store.ts`) has `save`, `load` and `list`. Every adapter validates with
`parseProject` on save and on load: invalid data is never written, and a corrupt entry is
reported, never replaced.

- `createMemoryProjectStore()` (`store.memory.ts`): for tests and tools.
- `createLocalProjectStore()` (`store.local.ts`): the browser adapter. It uses `localStorage`
  because its writes are synchronous: the save that runs on `pagehide` completes before the page
  unloads, so a reload never loses the last move. Projects are small (HTML and positions, no
  binary assets). An IndexedDB adapter can replace it behind the same interface when assets
  arrive.

Project data lives only in the browser. Nothing is written to the repo.

## Board

- One Excalidraw frame per artboard, id `artboard:<artboard id>`, labelled with the artboard
  name. Only artboard frames live on the board: other drawn or pasted elements are removed.
- Focus is one artboard id or none. A click on a frame focuses it; Escape, a click on empty board
  or "Close preview" clears it. A drag never changes focus.
- Drag a frame by its body or its label. Positions (x, y, w, h, z) save with the project
  250 ms after the last change, and at once on `pagehide`.

## Snapshots and the live preview

Artboard HTML is untrusted. `src/preview/sanitize.ts` parses it with `DOMParser` and removes
scripts, embeds, event handlers, `<link>`, `<meta>`, `<base>`, SVG animation and every URL that
is not `#fragment`, an image/media/font `data:` URL or `blob:`.

**Snapshot method.** An inactive artboard renders as an `<img>` whose source is a
`data:image/svg+xml` URL: the sanitised document is serialised as XHTML inside an SVG
`<foreignObject>` at the artboard's native size. Browsers render SVG used as an image with
scripts off and no external loads, so a snapshot runs no script and fetches nothing. Snapshots
are cached in memory by artboard id and revision (`SnapshotCache`) and are never saved.

**Live preview.** Only the focused artboard mounts an `<iframe>`:

- `srcdoc` (never `src`), `sandbox=""` (no `allow-same-origin`, no `allow-scripts`),
  `referrerpolicy="no-referrer"`;
- a CSP meta tag as the first element of `<head>`:
  `default-src 'none'; img-src data: blob:; media-src data: blob:; style-src 'unsafe-inline'; font-src data:; base-uri 'none'; form-action 'none'; frame-src 'none'; object-src 'none'`
  (no `connect-src`, no `script-src`);
- an opaque origin, so the app's storage and credentials never reach it.

On blur the iframe unmounts and the snapshot takes its place.

**Built app CSP.** The build adds a CSP to `index.html` that allows same-origin code and assets
only (`vite.config.ts`, `APP_CSP`). Excalidraw's canvas fonts are served from this app
(`/excalidraw-assets/fonts/`), and `build/excalidrawFontFallback.ts` replaces Excalidraw's esm.sh
font fallback with the same local path, in the build and in the dev pre-bundle. A test fails
when an Excalidraw upgrade changes that fallback.

## Mount points

Later slices (ZAB-23, ZAB-24, ZAB-26a) add UI from their own folder. Nothing in `src/app/` changes.

1. Create `src/<feature>/register.ts` or `register.tsx`. `src/app/discover.ts:6` imports every
   such module before the first render.
2. In it, call the registry from `src/app` (`src/app/index.ts`):
   - `registerView({ id, title, order?, Component })` (`src/app/registry.ts:93`): a main view.
     The board is view `"board"`, order 0. More than one view shows view chips in the toolbar.
   - `registerPanel({ id, title, side?: "left" | "right", order?, Component })`
     (`src/app/registry.ts:88`): a panel beside the active view.
   - `registerToolbarItem({ id, order?, Component })` (`src/app/registry.ts:98`): a control at
     the right end of the toolbar.
3. Components read and change the open project with `useCanvas()` (`src/app/context.tsx:27`):
   `project`, `updateProject(recipe)`, `focusedArtboardId`, `setFocusedArtboardId`, `saveState`,
   `saveError`. `updateProject` validates the result with `parseProject` and saves it.
4. Each `register*` call returns an unregister function. Call it from
   `import.meta.hot?.dispose(...)` so hot reload does not register twice
   (see `src/board/register.tsx:24`).

Ids match `^[a-z0-9][a-z0-9._-]{0,63}$` and must be unique per kind; order is ascending, then id.

## Fixture

`tests/fixtures/three-artboards.json` holds invented content only (a made-up candle shop): a web
page 1440x900, an ad 1080x1080 and a story 1080x1920, with inline CSS and SVG and no URLs. The
dev app loads it when the browser store is empty. The production build shows an empty state with
a "Load sample project" button instead.

## Design

Tokens come from origin-nature (zs design-styles), copied unchanged into
`src/app/tokens.css` as CSS custom properties; `index.html` declares the source with
`<meta name="design-source" content="origin-nature (zs design-styles)">`.

## Licences

`@excalidraw/excalidraw`: MIT. Inter, Roboto Mono and Cormorant Garamond via `@fontsource`:
SIL OFL 1.1. Excalidraw's own canvas fonts ship inside its package under their own licences and
are copied into the build unchanged.

## Known limits and follow-ups

- Wheel or trackpad scrolling over the live iframe scrolls the artboard, not the board.
- Only artboard frames persist on the board; free drawing is out of scope for C1.
- `blob:` images do not render in snapshots (an SVG image cannot read blob URLs). Use `data:`
  URLs until assets have their own store.
- While the board is mounted, the Excalidraw scene owns positions of existing frames. A position
  change made through `updateProject` is not applied to the scene, and the next drag overwrites
  it. New, renamed and removed artboards are applied. A slice that moves artboards needs a scene
  update path in `Board.tsx` first.
- ZAB-23 needs its own tsconfig if it adds server code; this one targets the browser.
- `@xyflow/react` is pinned in `package.json` for the flow view (ZAB-24) but nothing imports it yet.
- `canvas-tests` runs only when `canvas/**` or its workflow changes. If it becomes a required
  check, a PR that touches neither never reports it and stays blocked.
