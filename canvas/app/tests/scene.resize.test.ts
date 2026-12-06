import { describe, expect, it } from "vitest";
import { artboardSizes, frameIdFor, planFrameResizes, type SceneElement } from "../src/board/scene";
import type { Artboard } from "../src/core/types";

function artboard(id: string, width: number, height: number): Artboard {
  return { id, name: id, kind: "ad", width, height, content: { html: "" }, assetIds: [], revision: 0 };
}

function frame(artboardId: string, x: number, y: number, width: number, height: number, extra: Partial<SceneElement> = {}): SceneElement {
  return { id: frameIdFor(artboardId), type: "frame", x, y, width, height, isDeleted: false, name: artboardId, ...extra };
}

describe("planFrameResizes", () => {
  it("keeps the frame's scale and top-left corner when the artboard changes size", () => {
    const before = [artboard("ad", 1080, 1080)];
    const after = [artboard("ad", 1080, 1920)];
    expect(planFrameResizes([frame("ad", 100, 50, 540, 540)], after, artboardSizes(before))).toEqual([
      { elementId: "artboard:ad", artboardId: "ad", x: 100, y: 50, width: 540, height: 960 },
    ]);
  });

  it("uses the scale the board draws with when the frame is not in proportion", () => {
    const resizes = planFrameResizes([frame("ad", 0, 0, 1000, 500)], [artboard("ad", 2000, 2000)], artboardSizes([artboard("ad", 1000, 1000)]));
    expect(resizes[0]).toMatchObject({ width: 1000, height: 1000 });
  });

  it("anchors a frame drawn with negative width or height at its real top-left", () => {
    const resizes = planFrameResizes([frame("ad", 600, 300, -500, -250)], [artboard("ad", 200, 100)], artboardSizes([artboard("ad", 1000, 500)]));
    expect(resizes[0]).toMatchObject({ x: 100, y: 50, width: 100, height: 50 });
  });

  it("skips unchanged, new, frameless and deleted artboards", () => {
    const previous = artboardSizes([artboard("same", 100, 100), artboard("gone", 100, 100), artboard("deleted", 100, 100)]);
    const artboards = [artboard("same", 100, 100), artboard("new", 300, 300), artboard("gone", 200, 200), artboard("deleted", 200, 200)];
    const elements = [frame("same", 0, 0, 100, 100), frame("new", 0, 0, 300, 300), frame("deleted", 0, 0, 100, 100, { isDeleted: true })];
    expect(planFrameResizes(elements, artboards, previous)).toEqual([]);
  });
});
