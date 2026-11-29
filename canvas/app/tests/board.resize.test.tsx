import { render, waitFor } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import { Board } from "../src/board/Board";
import { frameIdFor } from "../src/board/scene";
import type { BoardState, Project } from "../src/core/types";
import { fixtureProject } from "./helpers";
import { mockExcalidraw } from "./mocks/excalidraw";

function frame(artboardId: string) {
  return mockExcalidraw.elements.find((element) => element.id === frameIdFor(artboardId));
}

function resizeAd(project: Project, width: number, height: number): Project {
  return { ...project, artboards: project.artboards.map((a) => (a.id === "ab-ad" ? { ...a, width, height, revision: a.revision + 1 } : a)) };
}

describe("board frames follow artboard size changes", () => {
  it("resizes the frame at its scale, anchored top-left, and reports the new position", async () => {
    const onBoardChange = vi.fn<(board: BoardState) => void>();
    const project = fixtureProject();
    const props = { focusedArtboardId: null, onFocusChange: () => {}, onBoardChange };
    const view = render(<Board project={project} {...props} />);
    await waitFor(() => expect(frame("ab-ad")).toMatchObject({ x: 1560, y: 0, width: 1080, height: 1080 }));

    // Shrink the frame to half size on the board first, as a user resize would.
    mockExcalidraw.editScene((elements) =>
      elements.map((element) => (element.id === frameIdFor("ab-ad") ? { ...element, width: 540, height: 540 } : element)),
    );
    view.rerender(<Board project={resizeAd(project, 1080, 1920)} {...props} />);

    await waitFor(() => expect(frame("ab-ad")).toMatchObject({ x: 1560, y: 0, width: 540, height: 960 }));
    await waitFor(() =>
      expect(onBoardChange).toHaveBeenLastCalledWith({
        positions: expect.objectContaining({ "ab-ad": expect.objectContaining({ x: 1560, y: 0, w: 540, h: 960 }) }),
      }),
    );
    expect(frame("ab-web")).toMatchObject({ width: 1440, height: 900 });
  });

  it("leaves frames alone when only the content changes", async () => {
    const project = fixtureProject();
    const props = { focusedArtboardId: null, onFocusChange: () => {}, onBoardChange: () => {} };
    const view = render(<Board project={project} {...props} />);
    await waitFor(() => expect(frame("ab-ad")).toBeDefined());
    const calls = mockExcalidraw.updateSceneCalls;
    view.rerender(
      <Board project={{ ...project, artboards: project.artboards.map((a) => ({ ...a, content: { html: "<p>new</p>" } })) }} {...props} />,
    );
    await new Promise((resolve) => setTimeout(resolve, 10));
    expect(mockExcalidraw.updateSceneCalls).toBe(calls);
    expect(frame("ab-ad")).toMatchObject({ width: 1080, height: 1080 });
  });
});
