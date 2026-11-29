/**
 * Excalidraw loads its canvas fonts from `window.EXCALIDRAW_ASSET_PATH`. Point it at this app's
 * own copy (served in dev and emitted in the build by the excalidrawFonts plugin in
 * vite.config.ts), so the board makes no request to a CDN. Imported first by main.tsx.
 */
declare global {
  interface Window {
    EXCALIDRAW_ASSET_PATH?: string | string[];
  }
}

window.EXCALIDRAW_ASSET_PATH = new URL(`${import.meta.env.BASE_URL}excalidraw-assets/`, window.location.origin).href;

export {};
