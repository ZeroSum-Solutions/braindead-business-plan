import { useMemo } from "react";
import type { Artboard } from "../core/types";
import { buildSrcdoc, PREVIEW_SANDBOX } from "./srcdoc";

/**
 * Live preview of the focused artboard: one sandboxed srcdoc iframe at the artboard's native
 * size. Only the focused artboard mounts it; on blur it unmounts and a snapshot takes its place.
 */
export function ArtboardPreview({ artboard }: { artboard: Artboard }) {
  const srcDoc = useMemo(() => buildSrcdoc(artboard.content.html), [artboard.content.html]);
  return (
    <iframe
      className="zs-preview"
      title={`${artboard.name} (live preview)`}
      sandbox={PREVIEW_SANDBOX}
      srcDoc={srcDoc}
      referrerPolicy="no-referrer"
      // Not a tab stop: the board takes focus back from the preview (Board.tsx), so Tab would loop.
      tabIndex={-1}
      width={artboard.width}
      height={artboard.height}
      data-testid="artboard-preview"
      data-artboard-id={artboard.id}
    />
  );
}
