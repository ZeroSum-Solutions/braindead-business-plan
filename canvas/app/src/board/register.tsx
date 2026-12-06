import { useCallback } from "react";
import { registerView, useCanvas } from "../app";
import type { BoardState } from "../core/types";
import { Board } from "./Board";

/** The board as the shell's first view. */
function BoardView() {
  const { project, updateProject, focusedArtboardId, setFocusedArtboardId } = useCanvas();
  const onBoardChange = useCallback(
    (board: BoardState) => updateProject((current) => ({ ...current, board })),
    [updateProject],
  );
  return (
    <Board
      key={project.id}
      project={project}
      focusedArtboardId={focusedArtboardId}
      onFocusChange={setFocusedArtboardId}
      onBoardChange={onBoardChange}
    />
  );
}

const unregister = registerView({ id: "board", title: "Board", order: 0, Component: BoardView });
import.meta.hot?.dispose(unregister);
