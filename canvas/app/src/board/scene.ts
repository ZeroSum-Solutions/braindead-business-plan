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
    .sort((a, b) => (positions[a.artboard.id]?.z ?? 0) - (positions[b.artboard.id]?.z ?? 0) || a.index - b.index)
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
    const position = stored[artboard.id];
    if (position === undefined) continue;
    out[artboard.id] = position;
    right = Math.max(right, position.x + position.w);
    topZ = Math.max(topZ, position.z);
  }
  let x = Number.isFinite(right) ? right + LAYOUT_GAP : 0;
  let z = Number.isFinite(topZ) ? Math.floor(topZ) + 1 : 0;
  for (const artboard of artboards) {
    if (out[artboard.id] !== undefined) continue;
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
    if (artboardId === null || !artboardIds.has(artboardId) || out[artboardId] !== undefined) continue;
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
    const p = a[key];
    const q = b[key];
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
      const position = positions[artboard.id] ?? { x: 0, y: 0, w: artboard.width, h: artboard.height, z: 0 };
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

/** An artboard's native size. */
export interface ArtboardSize {
  width: number;
  height: number;
}

/** A frame's new bounds after its artboard changed size. */
export interface FrameResize {
  elementId: string;
  artboardId: string;
  x: number;
  y: number;
  width: number;
  height: number;
}

/**
 * Frames to resize because their artboard's native size changed since `previous` was taken.
 * The frame keeps its current scale (the one the board draws with: the smaller of frame width
 * over artboard width and frame height over artboard height) and its top-left corner, so a
 * 1080x1080 artboard shown at half size becomes a 540x960 frame when it turns 1080x1920.
 * Artboards that are new, unchanged or without a live frame are skipped.
 */
export function planFrameResizes(
  elements: readonly SceneElement[],
  artboards: readonly Artboard[],
  previous: ReadonlyMap<string, ArtboardSize>,
): FrameResize[] {
  const byId = new Map(elements.map((element) => [element.id, element]));
  const out: FrameResize[] = [];
  for (const artboard of artboards) {
    const before = previous.get(artboard.id);
    if (before === undefined || (before.width === artboard.width && before.height === artboard.height)) continue;
    const elementId = frameIdFor(artboard.id);
    const element = byId.get(elementId);
    if (element === undefined || element.isDeleted) continue;
    const w = Math.max(1, Math.abs(element.width));
    const h = Math.max(1, Math.abs(element.height));
    const scale = Math.min(w / before.width, h / before.height);
    if (!Number.isFinite(scale) || scale <= 0) continue;
    out.push({
      elementId,
      artboardId: artboard.id,
      x: Math.min(element.x, element.x + element.width),
      y: Math.min(element.y, element.y + element.height),
      width: Math.max(1, artboard.width * scale),
      height: Math.max(1, artboard.height * scale),
    });
  }
  return out;
}

/** Each artboard's native size, for the next planFrameResizes call. */
export function artboardSizes(artboards: readonly Artboard[]): Map<string, ArtboardSize> {
  return new Map(artboards.map((artboard) => [artboard.id, { width: artboard.width, height: artboard.height }]));
}
