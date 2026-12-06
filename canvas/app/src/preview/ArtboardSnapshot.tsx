import { useMemo } from "react";
import type { Artboard, Asset } from "../core/types";
import { useResolvedAssets } from "./assets";
import { snapshotCache } from "./snapshot";

const NO_PROJECT_ASSETS: readonly Asset[] = [];

/**
 * Static image of an inactive artboard (no scripts, no network). See snapshot.ts. `assets` are the
 * project's assets, for `asset:` references in the HTML.
 */
export function ArtboardSnapshot({ artboard, assets = NO_PROJECT_ASSETS }: { artboard: Artboard; assets?: readonly Asset[] }) {
  const resolved = useResolvedAssets(artboard.content.html, assets);
  const src = useMemo(() => snapshotCache.get(artboard, resolved), [artboard, resolved]);
  return (
    <img
      className="zs-snapshot"
      src={src}
      width={artboard.width}
      height={artboard.height}
      alt={`${artboard.name} (snapshot)`}
      draggable={false}
      decoding="async"
      data-testid="artboard-snapshot"
      data-artboard-id={artboard.id}
    />
  );
}
