import { sanitizeArtboardHtml, type AssetUrls } from "./sanitize";

/**
 * Content Security Policy for the live preview, written as the first element of the srcdoc head.
 * Nothing loads from the network: no connect-src, no remote images, styles, fonts or frames.
 * Images, media and fonts may come only from data: or blob: URLs inside the artboard HTML,
 * including the data: URLs resolved for `asset:` references (assets.ts).
 */
export const PREVIEW_CSP = [
  "default-src 'none'",
  "img-src data: blob:",
  "media-src data: blob:",
  "style-src 'unsafe-inline'",
  "font-src data:",
  "base-uri 'none'",
  "form-action 'none'",
  "frame-src 'none'",
  "object-src 'none'",
].join("; ");

/**
 * Sandbox tokens for the preview iframe: none. With no tokens the frame has an opaque origin (no
 * allow-same-origin), so it cannot reach the app's storage, cookies or DOM; and it runs no scripts,
 * submits no forms, opens no pop-ups and cannot navigate the app. Adding allow-scripts later
 * needs a navigation guard first, because CSP cannot stop a script navigating its own frame.
 */
export const PREVIEW_SANDBOX = "";

/** Builds the srcdoc for one artboard: sanitised HTML with the preview CSP first in <head>. */
export function buildSrcdoc(html: string, assetUrls?: AssetUrls): string {
  const doc = sanitizeArtboardHtml(html, assetUrls);
  const csp = doc.createElement("meta");
  csp.setAttribute("http-equiv", "Content-Security-Policy");
  csp.setAttribute("content", PREVIEW_CSP);
  const referrer = doc.createElement("meta");
  referrer.setAttribute("name", "referrer");
  referrer.setAttribute("content", "no-referrer");
  doc.head.prepend(csp, referrer);
  return `<!doctype html>${doc.documentElement.outerHTML}`;
}
