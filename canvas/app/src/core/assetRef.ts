/**
 * Asset references in artboard HTML (C5). Artboard HTML names an asset as `asset:<assetId>`, in
 * any URL attribute or CSS url(), for example `<img src="asset:hero">`. The stored HTML keeps the
 * reference; the preview layer swaps in the asset's bytes at render time (src/preview/assets.ts),
 * so a project never holds inlined data: URLs for its assets.
 *
 * No DOM here: server code imports core too.
 */

/** The URL scheme of an asset reference. */
export const ASSET_REF_SCHEME = "asset:";

/** Same rule as ID_PATTERN in parse.ts. */
const ASSET_ID = /^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$/;
/** An asset reference that does not follow another scheme character, with an id that does not run on. */
const ASSET_REF_IN_TEXT = /(?<![A-Za-z0-9+.-])asset:([A-Za-z0-9][A-Za-z0-9._-]{0,127})(?![A-Za-z0-9._-])/gi;

/** The reference for an asset id: `asset:<assetId>`. */
export function assetRef(assetId: string): string {
  if (!ASSET_ID.test(assetId)) throw new Error(`not a valid asset id: ${JSON.stringify(assetId)}`);
  return `${ASSET_REF_SCHEME}${assetId}`;
}

/**
 * The asset id in a URL value such as an `src` attribute, or null when the value is not an asset
 * reference. The scheme is case-insensitive and surrounding ASCII whitespace is ignored, as browsers
 * do for URL attributes.
 */
export function parseAssetRef(value: string): string | null {
  const url = value.replace(/^[\t\n\f\r ]+|[\t\n\f\r ]+$/g, "");
  if (url.slice(0, ASSET_REF_SCHEME.length).toLowerCase() !== ASSET_REF_SCHEME) return null;
  const assetId = url.slice(ASSET_REF_SCHEME.length);
  return ASSET_ID.test(assetId) ? assetId : null;
}

/**
 * The asset ids an artboard's HTML references, each once, in order of first use. A text scan, not
 * a parse: it may also find `asset:` written in plain text, which only costs a lookup. Ids that are
 * not in the project resolve to nothing and render blank.
 */
export function assetRefsInHtml(html: string): string[] {
  const ids = new Set<string>();
  for (const match of html.matchAll(ASSET_REF_IN_TEXT)) {
    const assetId = match[1];
    if (assetId !== undefined) ids.add(assetId);
  }
  return [...ids];
}
