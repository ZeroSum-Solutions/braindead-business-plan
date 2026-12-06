import type { Artboard } from "../core/types";
import { NO_ASSETS, type ResolvedAssets } from "./assets";
import { sanitizeArtboardHtml, type AssetUrls } from "./sanitize";

/**
 * Snapshot method: the artboard HTML is sanitised (see sanitize.ts), serialised as XHTML and
 * wrapped in an SVG <foreignObject> at the artboard's native size. The board shows it as an
 * <img src="data:image/svg+xml,...">. Browsers render SVG images with scripts disabled and with
 * no external resource loads, so a snapshot can neither run code nor reach the network.
 * Snapshots are derived data: they live only in memory and are never saved with the project.
 */
const SVG_NS = "http://www.w3.org/2000/svg";

type SnapshotSource = Pick<Artboard, "width" | "height" | "content">;

function side(value: number): number {
  return Math.max(1, Math.round(value));
}

/** The snapshot as SVG markup. */
export function buildSnapshotSvg(artboard: SnapshotSource, assetUrls?: AssetUrls): string {
  const width = side(artboard.width);
  const height = side(artboard.height);
  const doc = sanitizeArtboardHtml(artboard.content.html, assetUrls);
  const root = doc.documentElement;
  // The root stands in for the iframe viewport: fixed to the artboard size and clipped.
  const authorStyle = root.getAttribute("style");
  const viewport = `width:${width}px;height:${height}px;overflow:hidden`;
  root.setAttribute("style", authorStyle ? `${authorStyle};${viewport}` : viewport);
  const xhtml = new XMLSerializer().serializeToString(root);
  return (
    `<svg xmlns="${SVG_NS}" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}">` +
    `<foreignObject x="0" y="0" width="${width}" height="${height}">${xhtml}</foreignObject></svg>`
  );
}

/** The snapshot as a data: URL for an <img>. */
export function snapshotDataUrl(artboard: SnapshotSource, assetUrls?: AssetUrls): string {
  return `data:image/svg+xml;charset=utf-8,${encodeURIComponent(buildSnapshotSvg(artboard, assetUrls))}`;
}

/** `<id>@<revision>`, plus `#<resolution key>` when the HTML references assets. */
export function snapshotKey(artboard: Pick<Artboard, "id" | "revision">, assets: ResolvedAssets = NO_ASSETS): string {
  const key = `${artboard.id}@${artboard.revision}`;
  return assets.key === "" ? key : `${key}#${assets.key}`;
}

/**
 * In-memory snapshot cache keyed by artboard id, revision and asset resolution state, so the
 * snapshot redraws once a referenced asset resolves. A new key replaces the older entry for the
 * same artboard; the cache holds at most `limit` entries.
 */
export class SnapshotCache {
  readonly #entries = new Map<string, { artboardId: string; url: string }>();
  readonly #limit: number;

  constructor(limit = 64) {
    this.#limit = limit;
  }

  get size(): number {
    return this.#entries.size;
  }

  get(artboard: Pick<Artboard, "id" | "revision" | "width" | "height" | "content">, assets: ResolvedAssets = NO_ASSETS): string {
    const key = snapshotKey(artboard, assets);
    const hit = this.#entries.get(key);
    if (hit !== undefined) return hit.url;
    const url = snapshotDataUrl(artboard, assets.urls);
    for (const [otherKey, entry] of this.#entries) {
      if (entry.artboardId === artboard.id) this.#entries.delete(otherKey);
    }
    this.#entries.set(key, { artboardId: artboard.id, url });
    while (this.#entries.size > this.#limit) {
      const oldest = this.#entries.keys().next().value;
      if (oldest === undefined) break;
      this.#entries.delete(oldest);
    }
    return url;
  }

  clear(): void {
    this.#entries.clear();
  }
}

/** The app-wide snapshot cache. */
export const snapshotCache = new SnapshotCache();
