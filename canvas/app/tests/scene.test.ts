import { describe, expect, it } from "vitest";
import {
  artboardIdOfElement,
  byStackingOrder,
  frameIdFor,
  hitTest,
  LAYOUT_GAP,
  layoutPositions,
  planReconcile,
  positionsFromScene,
  samePositions,
  viewportToScene,
  type SceneElement,
} from "../src/board/scene";
import type { Artboard } from "../src/core/types";
import { fixtureProject } from "./helpers";

function frame(artboardId: string, x: number, y: number, w: number, h: number, extra: Partial<SceneElement> = {}): SceneElement {
  return { id: frameIdFor(artboardId), type: "frame", x, y, width: w, height: h, isDeleted: false, name: artboardId, ...extra };
}

describe("board scene logic", () => {
  it("maps only artboard frames to artboard ids", () => {
    expect(artboardIdOfElement({ id: "artboard:ab-web", type: "frame" })).toBe("ab-web");
    expect(artboardIdOfElement({ id: "artboard:ab-web", type: "rectangle" })).toBeNull();
    expect(artboardIdOfElement({ id: "ab-web", type: "frame" })).toBeNull();
  });

  it("places artboards without a stored position to the right, above the rest", () => {
    const { artboards } = fixtureProject();
    const fresh = layoutPositions(artboards, {});
    expect(fresh).toEqual({
      "ab-web": { x: 0, y: 0, w: 1440, h: 900, z: 0 },
      "ab-ad": { x: 1440 + LAYOUT_GAP, y: 0, w: 1080, h: 1080, z: 1 },
      "ab-social": { x: 1440 + 1080 + 2 * LAYOUT_GAP, y: 0, w: 1080, h: 1920, z: 2 },
    });

    const partial = layoutPositions(artboards, { "ab-ad": { x: 100, y: 50, w: 500, h: 500, z: 4.5 } });
    expect(partial["ab-ad"]).toEqual({ x: 100, y: 50, w: 500, h: 500, z: 4.5 });
    expect(partial["ab-web"]).toEqual({ x: 600 + LAYOUT_GAP, y: 0, w: 1440, h: 900, z: 5 });
    expect(partial["ab-social"]).toEqual({ x: 600 + 1440 + 2 * LAYOUT_GAP, y: 0, w: 1080, h: 1920, z: 6 });
  });

  it("orders artboards bottom first by z, then by list order", () => {
    const { artboards } = fixtureProject();
    const ordered = byStackingOrder(artboards, {
      "ab-web": { x: 0, y: 0, w: 1, h: 1, z: 2 },
      "ab-ad": { x: 0, y: 0, w: 1, h: 1, z: 0 },
      "ab-social": { x: 0, y: 0, w: 1, h: 1, z: 0 },
    });
    expect(ordered.map((artboard) => artboard.id)).toEqual(["ab-ad", "ab-social", "ab-web"]);
  });

  it("reads positions from frames in scene order and skips everything else", () => {
    const ids = new Set(["ab-web", "ab-ad"]);
    const elements: SceneElement[] = [
      { id: "shape", type: "rectangle", x: 0, y: 0, width: 5, height: 5, isDeleted: false },
      frame("ab-ad", 10, 20, -300, 0.2),
      frame("ab-ghost", 0, 0, 10, 10),
      frame("ab-web", -5, -6, 1440, 900, { isDeleted: true }),
      frame("ab-web", 1, 2, 1440, 900),
    ];
    expect(positionsFromScene(elements, ids)).toEqual({
      "ab-ad": { x: 10, y: 20, w: 300, h: 1, z: 0 },
      "ab-web": { x: 1, y: 2, w: 1440, h: 900, z: 1 },
    });
  });

  it("compares positions by value", () => {
    const a = { one: { x: 1, y: 2, w: 3, h: 4, z: 0 } };
    expect(samePositions(a, { one: { ...a.one } })).toBe(true);
    expect(samePositions(a, { one: { ...a.one, z: 1 } })).toBe(false);
    expect(samePositions(a, { ...a, two: a.one })).toBe(false);
    expect(samePositions(a, { two: a.one })).toBe(false);
  });

  it("hit-tests the top-most frame that holds the point, edges included", () => {
    const positions = {
      low: { x: 0, y: 0, w: 100, h: 100, z: 0 },
      high: { x: 50, y: 50, w: 100, h: 100, z: 1 },
    };
    expect(hitTest(positions, { x: 75, y: 75 })).toBe("high");
    expect(hitTest(positions, { x: 10, y: 10 })).toBe("low");
    expect(hitTest(positions, { x: 0, y: 100 })).toBe("low");
    expect(hitTest(positions, { x: 151, y: 151 })).toBeNull();
  });

  it("maps a pointer to board coordinates through scroll, zoom and offset", () => {
    expect(viewportToScene({ clientX: 210, clientY: 120 }, { offsetLeft: 10, offsetTop: 20, scrollX: -100, scrollY: 30, zoom: 0.5 })).toEqual({
      x: 500,
      y: 170,
    });
    expect(viewportToScene({ clientX: 0, clientY: 0 }, { offsetLeft: 0, offsetTop: 0, scrollX: 0, scrollY: 0, zoom: 1 })).toEqual({ x: 0, y: 0 });
  });

  describe("planReconcile", () => {
    const { artboards } = fixtureProject();
    const positions = layoutPositions(artboards, {});
    const named = (id: string, x = 0) => {
      const artboard = artboards.find((candidate) => candidate.id === id);
      return frame(id, x, 0, 10, 10, { name: artboard?.name ?? null });
    };

    it("returns null when the scene holds exactly one named frame per artboard", () => {
      expect(planReconcile([named("ab-web"), named("ab-ad"), named("ab-social")], artboards, positions)).toBeNull();
    });

    it("creates missing frames, restores deleted ones, renames and removes strays", () => {
      const plan = planReconcile(
        [
          named("ab-web"),
          { ...named("ab-ad"), isDeleted: true },
          { id: "pasted", type: "rectangle", x: 0, y: 0, width: 1, height: 1, isDeleted: false },
          { id: "gone", type: "text", x: 0, y: 0, width: 1, height: 1, isDeleted: true },
        ],
        artboards.map((artboard) => (artboard.id === "ab-web" ? { ...artboard, name: "Renamed web" } : artboard)),
        positions,
      );
      expect(plan).toEqual({
        create: [{ artboardId: "ab-social", name: "Story 1080x1920", position: positions["ab-social"] }],
        update: [
          { elementId: "artboard:ab-web", name: "Renamed web", restore: false },
          { elementId: "artboard:ab-ad", name: "Ad 1080x1080", restore: true },
        ],
        remove: ["pasted"],
      });
    });

    it("removes frames of artboards that no longer exist", () => {
      const plan = planReconcile([named("ab-web"), named("ab-ad"), named("ab-social"), frame("ab-old", 0, 0, 1, 1)], artboards, positions);
      expect(plan).toEqual({ create: [], update: [], remove: ["artboard:ab-old"] });
    });
  });

  it("handles artboard ids that name Object.prototype members", () => {
    expect(positionsFromScene([frame("constructor", 5, 6, 10, 10)], new Set(["constructor"]))).toEqual({
      constructor: { x: 5, y: 6, w: 10, h: 10, z: 0 },
    });
    const board = { ...fixtureProject().artboards[0], id: "constructor", width: 10, height: 10 } as Artboard;
    expect(layoutPositions([board], {})).toEqual({ constructor: { x: 0, y: 0, w: 10, h: 10, z: 0 } });
    expect(byStackingOrder([board], {})).toEqual([board]);
    expect(planReconcile([], [board], {})?.create).toEqual([{ artboardId: "constructor", name: board.name, position: { x: 0, y: 0, w: 10, h: 10, z: 0 } }]);
    expect(samePositions({ constructor: { x: 1, y: 1, w: 1, h: 1, z: 0 } }, { toString: { x: 1, y: 1, w: 1, h: 1, z: 0 } })).toBe(false);
  });
});
