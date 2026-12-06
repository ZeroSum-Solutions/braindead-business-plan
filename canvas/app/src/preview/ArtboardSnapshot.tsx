import { useMemo } from "react";
import type { Artboard } from "../core/types";
import { snapshotCache } from "./snapshot";

/** Static image of an inactive artboard (no scripts, no network). See snapshot.ts. */
export function ArtboardSnapshot({ artboard }: { artboard: Artboard }) {
  const src = useMemo(() => snapshotCache.get(artboard), [artboard]);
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
