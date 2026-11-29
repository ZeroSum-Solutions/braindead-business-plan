import { render, waitFor } from "@testing-library/react";
import { StrictMode } from "react";
import { describe, expect, it } from "vitest";
import { Board } from "../src/board/Board";
import { frameIdFor } from "../src/board/scene";
import type { Artboard, Project } from "../src/core/types";
import { fixtureProject } from "./helpers";
import { mockExcalidraw } from "./mocks/excalidraw";

function view(project: Project) {
  return (
    <StrictMode>
      <Board project={project} focusedArtboardId={null} onFocusChange={() => {}} onBoardChange={() => {}} />
    </StrictMode>
  );
}

describe("Board under StrictMode", () => {
  it("reconciles an added artboard under StrictMode", async () => {
    const project = fixtureProject();
    const { rerender } = render(view(project));
    const added: Artboard = { ...(project.artboards[0] as Artboard), id: "ab-added", name: "Added" };
    rerender(view({ ...project, artboards: [...project.artboards, added] }));

    await waitFor(() => {
      const frame = mockExcalidraw.elements.find((element) => element.id === frameIdFor("ab-added"));
      expect(frame?.isDeleted ?? true).toBe(false);
    });
  });
});
