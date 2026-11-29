import { createReadStream, readdirSync, readFileSync, statSync } from "node:fs";
import { join, relative, resolve, sep } from "node:path";
import { fileURLToPath } from "node:url";
import react from "@vitejs/plugin-react";
import type { Plugin } from "vite";
import { excalidrawFontFallback } from "./build/excalidrawFontFallback.ts";
import { defineConfig } from "vitest/config";

const appDir = fileURLToPath(new URL(".", import.meta.url));

/**
 * Excalidraw loads its canvas fonts at run time from `window.EXCALIDRAW_ASSET_PATH` and falls back
 * to esm.sh. The app makes no network calls, so this plugin serves the fonts from node_modules in
 * dev and copies them into the build. `src/main.tsx` points EXCALIDRAW_ASSET_PATH at the same path.
 */
const EXCALIDRAW_ASSET_DIR = "excalidraw-assets";
const excalidrawFontsDir = resolve(appDir, "node_modules/@excalidraw/excalidraw/dist/prod/fonts");

function listFiles(dir: string): string[] {
  return readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const path = join(dir, entry.name);
    return entry.isDirectory() ? listFiles(path) : [path];
  });
}

function excalidrawFonts(): Plugin {
  const prefix = `/${EXCALIDRAW_ASSET_DIR}/fonts/`;
  return {
    name: "zs-canvas:excalidraw-fonts",
    configureServer(server) {
      server.middlewares.use((req, res, next) => {
        const url = req.url?.split("?")[0] ?? "";
        if (!url.startsWith(prefix)) return next();
        const file = resolve(excalidrawFontsDir, decodeURIComponent(url.slice(prefix.length)));
        // Serve only regular files inside the fonts directory (no path traversal).
        if (!file.startsWith(excalidrawFontsDir + sep) || !statSync(file, { throwIfNoEntry: false })?.isFile()) {
          res.statusCode = 404;
          res.end();
          return;
        }
        res.setHeader("Content-Type", file.endsWith(".woff2") ? "font/woff2" : "application/octet-stream");
        createReadStream(file).pipe(res);
      });
    },
    generateBundle() {
      for (const file of listFiles(excalidrawFontsDir)) {
        const name = relative(excalidrawFontsDir, file).split(sep).join("/");
        this.emitFile({
          type: "asset",
          fileName: `${EXCALIDRAW_ASSET_DIR}/fonts/${name}`,
          source: readFileSync(file),
        });
      }
    },
  };
}

/**
 * Content Security Policy for the built app. It allows same-origin code and assets only, so the
 * bundle cannot reach a third-party host even if a dependency tries (for example Excalidraw's
 * esm.sh font fallback). Dev mode has no CSP because Vite injects inline scripts and a websocket.
 * The preview iframe inherits this policy and adds its own stricter one (src/preview/srcdoc.ts).
 */
export const APP_CSP = [
  "default-src 'self'",
  "script-src 'self'",
  "style-src 'self' 'unsafe-inline'",
  "img-src 'self' data: blob:",
  "font-src 'self' data:",
  "connect-src 'self'",
  "worker-src 'self' blob:",
  "frame-src 'self'",
  "object-src 'none'",
  "base-uri 'none'",
  "form-action 'none'",
].join("; ");

function appCsp(): Plugin {
  return {
    name: "zs-canvas:app-csp",
    apply: "build",
    transformIndexHtml() {
      return [
        {
          tag: "meta",
          attrs: { "http-equiv": "Content-Security-Policy", content: APP_CSP },
          injectTo: "head-prepend",
        },
      ];
    },
  };
}

export default defineConfig({
  plugins: [react(), excalidrawFonts(), excalidrawFontFallback(EXCALIDRAW_ASSET_DIR), appCsp()],
  // Dev pre-bundles dependencies outside the plugin pipeline above; apply the same rewrite there.
  optimizeDeps: {
    rolldownOptions: { plugins: [excalidrawFontFallback(EXCALIDRAW_ASSET_DIR)] },
  },
  build: {
    chunkSizeWarningLimit: 4096,
  },
  test: {
    environment: "jsdom",
    include: ["tests/**/*.test.{ts,tsx}", "src/**/*.test.{ts,tsx}"],
    setupFiles: ["tests/setup.ts"],
    restoreMocks: true,
  },
});
