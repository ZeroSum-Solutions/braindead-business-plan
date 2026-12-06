/**
 * Excalidraw appends an esm.sh URL to every font face as a fallback source. The browser never needs
 * it (the first source is this app's own copy, see vite.config.ts), but the URL still sits in the
 * bundle and Chrome checks each one against the CSP, which logs a blocked esm.sh request per font
 * subset. This rewrite points the fallback at the same local font directory, so the app holds no
 * third-party font URL at all. It throws when the pattern is gone (an Excalidraw upgrade): check
 * the new fallback by hand then.
 */
const ESM_SH_FALLBACK = /`https:\/\/esm\.sh\/[\s\S]*?\/dist\/prod\/`/;

export function rewriteExcalidrawFontFallback(code: string, id: string, assetDir: string): string | null {
  if (!/[\\/]@excalidraw[\\/]excalidraw[\\/]/.test(id) || !code.includes("esm.sh")) return null;
  const local = `new URL(${JSON.stringify(`${assetDir}/`)}, document.baseURI).href`;
  const next = code.replace(ESM_SH_FALLBACK, local);
  if (next.includes("esm.sh")) {
    throw new Error(`zs-canvas: Excalidraw's esm.sh font fallback in ${id} has changed; update ESM_SH_FALLBACK`);
  }
  return next;
}

/** The rewrite as a Vite/Rolldown plugin (build pipeline and dev dependency pre-bundling). */
export function excalidrawFontFallback(assetDir: string) {
  return {
    name: "zs-canvas:excalidraw-font-fallback",
    transform(code: string, id: string) {
      return rewriteExcalidrawFontFallback(code, id, assetDir);
    },
  };
}
