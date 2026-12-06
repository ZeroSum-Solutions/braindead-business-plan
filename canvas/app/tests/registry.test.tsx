import { act, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it } from "vitest";
import { discoveredFeatures } from "../src/app/discover";
import { App } from "../src/app/App";
import { registerPanel, registerToolbarItem, registerView, useCanvas, type Unregister } from "../src/app";
import { getPanels, getToolbarItems, getViews } from "../src/app/registry";
import { createMemoryProjectStore } from "../src/core/store.memory";
import { mockExcalidraw } from "./mocks/excalidraw";

const cleanups: Unregister[] = [];
function keep(unregister: Unregister): Unregister {
  cleanups.push(unregister);
  return unregister;
}

afterEach(() => {
  for (const unregister of cleanups.splice(0)) unregister();
});

function Nothing() {
  return null;
}

describe("feature discovery", () => {
  it("imports every src/<feature>/register module, including the board", () => {
    expect(discoveredFeatures).toContain("../board/register.tsx");
    expect(getViews().map((view) => view.id)).toContain("board");
  });
});

describe("mount-point registry", () => {
  it("orders by `order`, then id, and unregisters once", () => {
    const b = keep(registerPanel({ id: "test-b", title: "B", order: 5, Component: Nothing }));
    keep(registerPanel({ id: "test-a", title: "A", order: 5, Component: Nothing }));
    keep(registerPanel({ id: "test-c", title: "C", order: 1, Component: Nothing }));
    expect(getPanels().map((panel) => panel.id)).toEqual(["test-c", "test-a", "test-b"]);

    b();
    b();
    expect(getPanels().map((panel) => panel.id)).toEqual(["test-c", "test-a"]);
  });

  it("refuses duplicate and malformed ids", () => {
    keep(registerToolbarItem({ id: "test-item", Component: Nothing }));
    expect(() => registerToolbarItem({ id: "test-item", Component: Nothing })).toThrow(/already registered/);
    expect(() => registerView({ id: "Bad Id", title: "x", Component: Nothing })).toThrow(/must match/);
    expect(() => registerPanel({ id: "", title: "x", Component: Nothing })).toThrow(/must match/);
    expect(getToolbarItems().map((item) => item.id)).toEqual(["test-item"]);
  });

  it("mounts registered panels, views and toolbar items in the shell without editing it", async () => {
    function ProjectNamePanel() {
      const { project, focusedArtboardId } = useCanvas();
      return (
        <p data-testid="panel-content">
          {project.name} / {project.artboards.length} artboards / focus {focusedArtboardId ?? "none"}
        </p>
      );
    }
    function FocusWebButton() {
      const { setFocusedArtboardId } = useCanvas();
      return (
        <button type="button" onClick={() => setFocusedArtboardId("ab-web")}>
          Focus web
        </button>
      );
    }
    function FlowStub() {
      return <p data-testid="second-view">Second view</p>;
    }
    keep(registerPanel({ id: "test-left", title: "Left panel", side: "left", Component: ProjectNamePanel }));
    keep(registerToolbarItem({ id: "test-focus", Component: FocusWebButton }));
    keep(registerView({ id: "test-view", title: "Second", order: 50, Component: FlowStub }));

    render(<App store={createMemoryProjectStore()} seedOnEmpty />);
    await screen.findByTestId("board");

    expect(screen.getByTestId("panels-left")).toHaveTextContent("Left panel");
    expect(screen.getByTestId("panel-content")).toHaveTextContent("Demo: three artboards / 3 artboards / focus none");

    fireEvent.click(screen.getByRole("button", { name: "Focus web" }));
    expect(screen.getByTestId("panel-content")).toHaveTextContent("focus ab-web");
    expect(document.querySelectorAll("iframe")).toHaveLength(1);

    fireEvent.click(screen.getByRole("button", { name: "Second" }));
    expect(screen.getByTestId("second-view")).toBeInTheDocument();
    expect(mockExcalidraw.mounted).toBe(false);
  });

  it("updates a mounted shell when a feature registers late", async () => {
    render(<App store={createMemoryProjectStore()} seedOnEmpty />);
    await screen.findByTestId("board");
    expect(screen.queryByTestId("panels-right")).toBeNull();

    act(() => {
      keep(registerPanel({ id: "test-late", title: "Late panel", Component: Nothing }));
    });
    expect(screen.getByTestId("panels-right")).toHaveTextContent("Late panel");
  });

  it("useCanvas throws outside the shell", () => {
    function Outside() {
      useCanvas();
      return null;
    }
    const quiet = console.error;
    console.error = () => {};
    try {
      expect(() => render(<Outside />)).toThrow(/useCanvas/);
    } finally {
      console.error = quiet;
    }
  });
});
