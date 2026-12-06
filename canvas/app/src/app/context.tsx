import { createContext, useContext } from "react";
import type { Project } from "../core/types";

export type SaveState = "saved" | "pending" | "saving" | "error";

/** What registered views, panels and toolbar items can read and change. */
export interface CanvasContextValue {
  /** The open project. Treat it as immutable. */
  project: Project;
  /**
   * Replaces the project with `recipe(current)`. The result is validated with parseProject
   * (an invalid project throws and changes nothing), `updatedAt` is set, and the project is
   * saved after a short delay. Bump `artboard.revision` when content or size changes
   * (`updateArtboard` in core/project.ts does this).
   */
  updateProject: (recipe: (project: Project) => Project) => void;
  /** The focused artboard (the one live preview), or null. */
  focusedArtboardId: string | null;
  setFocusedArtboardId: (artboardId: string | null) => void;
  saveState: SaveState;
  /** The last save error, while `saveState` is "error". */
  saveError: string | null;
}

export const CanvasContext = createContext<CanvasContextValue | null>(null);

export function useCanvas(): CanvasContextValue {
  const value = useContext(CanvasContext);
  if (value === null) throw new Error("useCanvas() must be used inside the canvas shell");
  return value;
}
