import type { Artboard, BoardPosition } from "../core/types";

/**
 * Pure board logic, kept apart from Excalidraw so it can be tested directly.
 * Each artboard is one Excalidraw frame with the id `artboard:<artboard id>`.
 */

export type Positions = Record<string, BoardPosition>;

export const FRAME_ID_PREFIX = "artboard:";
/** Space between artboards placed by `layoutPositions`. */
export const LAYOUT_GAP = 120;

/** The element fields the board reads from Excalidraw. */
export interface SceneElement {
  readonly id: string;
  readonly type: string;
  readonly x: number;
  readonly y: number;
  readonly width: number;
  readonly height: number;
  readonly isDeleted: boolean;
  readonly name?: string | null;
}

/**
 * The stored position of an artboard. Positions are keyed by artboard id, and an id may name an
 * Object.prototype member (`constructor`), so a lookup checks own keys only.
 */
export function positionOf(positions: Positions, artboardId: string): BoardPosition | undefined {
  return Object.hasOwn(positions, artboardId) ? positions[artboardId] : undefined;
}

export function frameIdFor(artboardId: string): string {
  return `${FRAME_ID_PREFIX}${artboardId}`;
}

/** The artboard id a scene element stands for, or null for anything that is not an artboard frame. */
export function artboardIdOfElement(element: Pick<SceneElement, "id" | "type">): string | null {
  return element.type === "frame" && element.id.startsWith(FRAME_ID_PREFIX) ? element.id.slice(FRAME_ID_PREFIX.length) : null;
}

/** Artboards in stacking order, bottom first. */
export function byStackingOrder(artboards: readonly Artboard[], positions: Positions): Artboard[] {
  return artboards
    .map((artboard, index) => ({ artboard, index }))
    .sort((a, b) => (positionOf(positions, a.artboard.id)?.z ?? 0) - (positionOf(positions, b.artboard.id)?.z ?? 0) || a.index - b.index)
    .map(({ artboard }) => artboard);
}

/**
 * A position for every artboard. Stored positions stay as they are; an artboard without one is
 * placed at native size in a row to the right of the others, above them in stacking order.
 */
export function layoutPositions(artboards: readonly Artboard[], stored: Positions): Positions {
  const out: Positions = {};
  let right = Number.NEGATIVE_INFINITY;
  let topZ = Number.NEGATIVE_INFINITY;
  for (const artboard of artboards) {
    const position = positionOf(stored, artboard.id);
    if (position === undefined) continue;
    out[artboard.id] = position;
    right = Math.max(right, position.x + position.w);
    topZ = Math.max(topZ, position.z);
  }
  let x = Number.isFinite(right) ? right + LAYOUT_GAP : 0;
  let z = Number.isFinite(topZ) ? Math.floor(topZ) + 1 : 0;
  for (const artboard of artboards) {
    if (positionOf(out, artboard.id) !== undefined) continue;
    out[artboard.id] = { x, y: 0, w: artboard.width, h: artboard.height, z };
    x += artboard.width + LAYOUT_GAP;
    z += 1;
  }
  return out;
}

/**
 * Positions of the artboard frames in the scene. z is the frame's rank in scene order (0 at the
 * bottom). Deleted frames and frames of unknown artboards are skipped.
 */
export function positionsFromScene(elements: readonly SceneElement[], artboardIds: ReadonlySet<string>): Positions {
  const out: Positions = {};
  let z = 0;
  for (const element of elements) {
    if (element.isDeleted) continue;
    const artboardId = artboardIdOfElement(element);
    if (artboardId === null || !artboardIds.has(artboardId) || positionOf(out, artboardId) !== undefined) continue;
    out[artboardId] = {
      x: element.x,
      y: element.y,
      w: Math.max(1, Math.abs(element.width)),
      h: Math.max(1, Math.abs(element.height)),
      z: z++,
    };
  }
  return out;
}

export function samePositions(a: Positions, b: Positions): boolean {
  const keys = Object.keys(a);
  if (keys.length !== Object.keys(b).length) return false;
  return keys.every((key) => {
    const p = positionOf(a, key);
    const q = positionOf(b, key);
    return p !== undefined && q !== undefined && p.x === q.x && p.y === q.y && p.w === q.w && p.h === q.h && p.z === q.z;
  });
}

/** The Excalidraw viewport fields needed to map a pointer to board coordinates. */
export interface ViewportState {
  offsetLeft: number;
  offsetTop: number;
  scrollX: number;
  scrollY: number;
  zoom: number;
}

/** Maps a pointer position (client pixels) to board (scene) coordinates, as Excalidraw does. */
export function viewportToScene(pointer: { clientX: number; clientY: number }, viewport: ViewportState): { x: number; y: number } {
  return {
    x: (pointer.clientX - viewport.offsetLeft) / viewport.zoom - viewport.scrollX,
    y: (pointer.clientY - viewport.offsetTop) / viewport.zoom - viewport.scrollY,
  };
}

/** The top-most artboard whose frame contains the point (board coordinates), or null. */
export function hitTest(positions: Positions, point: { x: number; y: number }): string | null {
  const entries = Object.entries(positions).sort(([, a], [, b]) => b.z - a.z);
  for (const [artboardId, p] of entries) {
    if (point.x >= p.x && point.x <= p.x + p.w && point.y >= p.y && point.y <= p.y + p.h) return artboardId;
  }
  return null;
}

export interface ReconcilePlan {
  /** Artboards with no frame in the scene: create one at this position. */
  create: { artboardId: string; name: string; position: BoardPosition }[];
  /** Frames to restore (undelete) or rename to the artboard's name. */
  update: { elementId: string; name: string; restore: boolean }[];
  /** Elements that are not artboard frames: delete them. */
  remove: string[];
}

/**
 * What the scene needs so that it holds exactly one frame per artboard, named after it, and
 * nothing else. Returns null when the scene is already correct. Only artboard frames live on the
 * board: anything else drawn, pasted or duplicated there is removed.
 */
export function planReconcile(
  elements: readonly SceneElement[],
  artboards: readonly Artboard[],
  positions: Positions,
): ReconcilePlan | null {
  const plan: ReconcilePlan = { create: [], update: [], remove: [] };
  const byId = new Map(elements.map((element) => [element.id, element]));
  const frameIds = new Set<string>();
  for (const artboard of artboards) {
    const frameId = frameIdFor(artboard.id);
    frameIds.add(frameId);
    const element = byId.get(frameId);
    if (element === undefined) {
      const position = positionOf(positions, artboard.id) ?? { x: 0, y: 0, w: artboard.width, h: artboard.height, z: 0 };
      plan.create.push({ artboardId: artboard.id, name: artboard.name, position });
    } else if (element.isDeleted || element.name !== artboard.name) {
      plan.update.push({ elementId: frameId, name: artboard.name, restore: element.isDeleted });
    }
  }
  for (const element of elements) {
    if (!element.isDeleted && !frameIds.has(element.id)) plan.remove.push(element.id);
  }
  return plan.create.length + plan.update.length + plan.remove.length === 0 ? null : plan;
}
