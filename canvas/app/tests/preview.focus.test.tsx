import { act, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import "../src/board/register";
import { App } from "../src/app/App";
import { frameIdFor } from "../src/board/scene";
import { createMemoryProjectStore, MemoryStorage } from "../src/core/store.memory";
import { projectKey } from "../src/core/store";
import { mockExcalidraw } from "./mocks/excalidraw";

/** Board points inside each fixture artboard (positions from the fixture). */
const INSIDE = {
  web: { x: 720, y: 450 },
  ad: { x: 2100, y: 540 },
  social: { x: 3300, y: 960 },
  empty: { x: 1500, y: 1500 },
};

function iframeIds(): string[] {
  return [...document.querySelectorAll("iframe")].map((iframe) => iframe.dataset.artboardId ?? "");
}

async function openSeededApp(storage = new MemoryStorage()) {
  render(<App store={createMemoryProjectStore(storage)} seedOnEmpty />);
  await screen.findByTestId("board");
  return storage;
}

describe("focus and the live preview", () => {
  it("mounts 0, then 1, then 1 for artboard 3, then 0 iframes", async () => {
    await openSeededApp();
    expect(iframeIds()).toEqual([]);
    expect(screen.getAllByTestId("artboard-snapshot")).toHaveLength(3);

    mockExcalidraw.click(INSIDE.web, frameIdFor("ab-web"));
    expect(iframeIds()).toEqual(["ab-web"]);
    expect(screen.getAllByTestId("artboard-snapshot").map((img) => img.dataset.artboardId)).toEqual(["ab-ad", "ab-social"]);

    mockExcalidraw.click(INSIDE.social);
    expect(iframeIds()).toEqual(["ab-social"]);
    expect(screen.getAllByTestId("artboard-snapshot").map((img) => img.dataset.artboardId)).toEqual(["ab-web", "ab-ad"]);

    act(() => {
      fireEvent.keyDown(window, { key: "Escape" });
    });
    expect(iframeIds()).toEqual([]);
    expect(screen.getAllByTestId("artboard-snapshot")).toHaveLength(3);
  });

  it("clears focus on a click on empty board", async () => {
    await openSeededApp();
    mockExcalidraw.click(INSIDE.ad);
    expect(iframeIds()).toEqual(["ab-ad"]);

    mockExcalidraw.click(INSIDE.empty);
    expect(iframeIds()).toEqual([]);
  });

  it("clears focus on a click on empty board with the hand tool", async () => {
    await openSeededApp();
    mockExcalidraw.click(INSIDE.ad);
    expect(iframeIds()).toEqual(["ab-ad"]);

    mockExcalidraw.setTool("hand");
    mockExcalidraw.handClick(INSIDE.empty);
    expect(iframeIds()).toEqual([]);
  });

  it("focuses the artboard under a click with the hand tool, and a pan changes nothing", async () => {
    await openSeededApp();
    mockExcalidraw.setTool("hand");
    mockExcalidraw.handClick(INSIDE.ad);
    expect(iframeIds()).toEqual(["ab-ad"]);

    mockExcalidraw.handDrag(INSIDE.ad, INSIDE.empty);
    expect(iframeIds()).toEqual(["ab-ad"]);
  });

  it("clears focus from the toolbar's Close preview button", async () => {
    await openSeededApp();
    mockExcalidraw.click(INSIDE.web);
    expect(screen.getByTestId("focus-status")).toHaveTextContent("Web page 1440x900");

    fireEvent.click(screen.getByRole("button", { name: /close preview/i }));
    expect(iframeIds()).toEqual([]);
    expect(screen.queryByTestId("focus-status")).toBeNull();
  });

  it("does not change focus at the end of a drag", async () => {
    await openSeededApp();
    mockExcalidraw.drag(INSIDE.web, { x: 900, y: 600 });
    expect(iframeIds()).toEqual([]);
  });

  it("saves a moved frame's position with the project", async () => {
    const storage = await openSeededApp();
    mockExcalidraw.moveFrame(frameIdFor("ab-ad"), { x: 1600, y: 1200 });

    await waitFor(() => {
      const saved = JSON.parse(storage.getItem(projectKey("demo-three-artboards")) ?? "{}");
      expect(saved.board.positions["ab-ad"]).toEqual({ x: 1600, y: 1200, w: 1080, h: 1080, z: 1 });
    });
    await waitFor(() => expect(screen.getByRole("status")).toHaveTextContent("Saved"));
  });

  it("keeps overlays in step with the Excalidraw viewport", async () => {
    await openSeededApp();
    mockExcalidraw.setViewport({ scrollX: -100, scrollY: 40, zoom: 0.5 });

    const layer = screen.getAllByTestId("artboard-slot")[0]?.parentElement as HTMLElement;
    expect(layer.style.transform).toBe("scale(0.5) translate(-100px, 40px)");
  });

  it("returns keyboard focus to the board when the preview takes it", async () => {
    await openSeededApp();
    mockExcalidraw.click(INSIDE.web, frameIdFor("ab-web"));
    const iframe = document.querySelector("iframe") as HTMLIFrameElement;
    // jsdom fires no focus events for an iframe; a browser blurs the parent window when focus
    // moves into a child frame, so the test sends that event itself.
    act(() => {
      iframe.focus();
      window.dispatchEvent(new FocusEvent("blur"));
    });
    await act(() => new Promise((resolve) => setTimeout(resolve, 0)));
    expect(document.activeElement).not.toBe(iframe);
    // Excalidraw's own container holds the keyboard handler, so focus must land there.
    expect(document.activeElement).toBe(screen.getByTestId("excalidraw"));
    act(() => {
      fireEvent.keyDown(document.activeElement ?? document.body, { key: "Escape" });
    });
    expect(iframeIds()).toEqual([]);
  });
});
