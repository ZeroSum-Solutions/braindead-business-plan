import { useMemo } from "react";
import type { Artboard, Asset } from "../core/types";
import { useResolvedAssets } from "./assets";
import { buildSrcdoc, PREVIEW_SANDBOX } from "./srcdoc";

const NO_PROJECT_ASSETS: readonly Asset[] = [];

/**
 * Live preview of the focused artboard: one sandboxed srcdoc iframe at the artboard's native
 * size. Only the focused artboard mounts it; on blur it unmounts and a snapshot takes its place.
 * `assets` are the project's assets, for `asset:` references in the HTML.
 */
export function ArtboardPreview({ artboard, assets = NO_PROJECT_ASSETS }: { artboard: Artboard; assets?: readonly Asset[] }) {
  const resolved = useResolvedAssets(artboard.content.html, assets);
  const srcDoc = useMemo(() => buildSrcdoc(artboard.content.html, resolved.urls), [artboard.content.html, resolved]);
  return (
    <iframe
      className="zs-preview"
      title={`${artboard.name} (live preview)`}
      sandbox={PREVIEW_SANDBOX}
      srcDoc={srcDoc}
      referrerPolicy="no-referrer"
      width={artboard.width}
      height={artboard.height}
      data-testid="artboard-preview"
      data-artboard-id={artboard.id}
    />
  );
}
