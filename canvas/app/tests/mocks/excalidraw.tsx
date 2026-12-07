/**
 * Test double for @excalidraw/excalidraw (jsdom has no canvas). It keeps a scene of plain
 * elements, hands the Board a small imperative API and emits onChange like the real component.
 * `mockExcalidraw` drives it from tests: clicks, frame drags, viewport changes and scene edits.
 */
import { act, useEffect } from "react";
import type { ExcalidrawProps } from "@excalidraw/excalidraw/types";

export interface MockElement {
  id: string;
  type: string;
  x: number;
  y: number;
  width: number;
  height: number;
  isDeleted: boolean;
  name: string | null;
  customData?: Record<string, unknown>;
  version: number;
}

interface MockAppState {
  activeTool: { type: string };
  cursorButton: "up" | "down";
  newElement: null;
  editingTextElement: null;
  editingFrame: null;
  resizingElement: null;
  selectedElementsAreBeingDragged: boolean;
  selectedElementIds: Record<string, true>;
  scrollX: number;
  scrollY: number;
  zoom: { value: number };
  offsetLeft: number;
  offsetTop: number;
}

function freshAppState(): MockAppState {
  return {
    activeTool: { type: "selection" },
    cursorButton: "up",
    newElement: null,
    editingTextElement: null,
    editingFrame: null,
    resizingElement: null,
    selectedElementsAreBeingDragged: false,
    selectedElementIds: {},
    scrollX: 0,
    scrollY: 0,
    zoom: { value: 1 },
    offsetLeft: 0,
    offsetTop: 0,
  };
}

const state = {
  props: null as ExcalidrawProps | null,
  elements: [] as MockElement[],
  appState: freshAppState(),
  scrollToContentCalls: 0,
  updateSceneCalls: 0,
};

function emit(): void {
  state.props?.onChange?.(state.elements as never, state.appState as never, {} as never);
}

const api = {
  updateScene(scene: { elements?: readonly MockElement[]; appState?: Partial<MockAppState> }) {
    state.updateSceneCalls++;
    if (scene.elements) state.elements = [...scene.elements];
    if (scene.appState) state.appState = { ...state.appState, ...scene.appState };
    emit();
  },
  getSceneElementsIncludingDeleted: () => state.elements,
  getSceneElements: () => state.elements.filter((element) => !element.isDeleted),
  getAppState: () => state.appState,
  scrollToContent: () => {
    state.scrollToContentCalls++;
  },
  setActiveTool: (tool: { type: string }) => {
    state.appState = { ...state.appState, activeTool: { type: tool.type } };
  },
};

export const CaptureUpdateAction = { IMMEDIATELY: "IMMEDIATELY", NEVER: "NEVER", EVENTUALLY: "EVENTUALLY" } as const;

interface Skeleton {
  type: string;
  id?: string;
  x: number;
  y: number;
  width?: number;
  height?: number;
  name?: string;
  customData?: Record<string, unknown>;
}

let generated = 0;

export function convertToExcalidrawElements(skeletons: readonly Skeleton[] | null): MockElement[] {
  return (skeletons ?? []).map((skeleton) => ({
    id: skeleton.id ?? `generated-${++generated}`,
    type: skeleton.type,
    x: skeleton.x,
    y: skeleton.y,
    width: skeleton.width ?? 100,
    height: skeleton.height ?? 100,
    isDeleted: false,
    name: skeleton.name ?? null,
    customData: skeleton.customData,
    version: 1,
  }));
}

export function newElementWith<T extends MockElement>(element: T, updates: Partial<T>): T {
  return { ...element, ...updates, version: element.version + 1 };
}

export function Excalidraw(props: ExcalidrawProps) {
  state.props = props;
  useEffect(() => {
    const data = props.initialData;
    const elements = data && typeof data === "object" && "elements" in data ? data.elements : undefined;
    state.elements = [...((elements ?? []) as readonly unknown[] as readonly MockElement[])];
    state.appState = freshAppState();
    props.excalidrawAPI?.(api as never);
    emit();
    return () => {
      state.props = null;
    };
    // Mount only, like Excalidraw's initialData.
  }, []);
  return (
    <div data-testid="excalidraw" className="excalidraw excalidraw-container" tabIndex={0}>
      <canvas data-testid="excalidraw-canvas" />
    </div>
  );
}

export const mockExcalidraw = {
  get mounted(): boolean {
    return state.props !== null;
  },
  get props(): ExcalidrawProps | null {
    return state.props;
  },
  get elements(): readonly MockElement[] {
    return state.elements;
  },
  get scrollToContentCalls(): number {
    return state.scrollToContentCalls;
  },
  get updateSceneCalls(): number {
    return state.updateSceneCalls;
  },
  reset(): void {
    state.props = null;
    state.elements = [];
    state.appState = freshAppState();
    state.scrollToContentCalls = 0;
    state.updateSceneCalls = 0;
  },
  /** A click (pointer down and up in one place) at a board point; `hitId` is the element Excalidraw hit. */
  click(point: { x: number; y: number }, hitId?: string): void {
    const hit = hitId === undefined ? null : (state.elements.find((element) => element.id === hitId) ?? null);
    act(() => {
      state.props?.onPointerUp?.(
        state.appState.activeTool as never,
        { origin: point, lastCoords: point, drag: { hasOccurred: false }, hit: { element: hit } } as never,
      );
    });
  },
  /** Picks the active tool, as the toolbar does. */
  setTool(type: string): void {
    state.appState = { ...state.appState, activeTool: { type } };
  },
  /**
   * A click under the hand tool. Real Excalidraw pans through its own pointer handlers and never
   * calls `onPointerUp`, so this sends the DOM pointer events and nothing else.
   */
  handClick(point: { x: number; y: number }): void {
    const canvas = document.querySelector<HTMLCanvasElement>('[data-testid="excalidraw-canvas"]');
    if (canvas === null) throw new Error("no mock canvas");
    const init = { clientX: point.x, clientY: point.y, button: 0, bubbles: true };
    act(() => {
      canvas.dispatchEvent(new MouseEvent("pointerdown", init));
      window.dispatchEvent(new MouseEvent("pointerup", init));
    });
  },
  /** A pan under the hand tool: the pointer goes down in one place and up in another. */
  handDrag(from: { x: number; y: number }, to: { x: number; y: number }): void {
    const canvas = document.querySelector<HTMLCanvasElement>('[data-testid="excalidraw-canvas"]');
    if (canvas === null) throw new Error("no mock canvas");
    act(() => {
      canvas.dispatchEvent(new MouseEvent("pointerdown", { clientX: from.x, clientY: from.y, button: 0, bubbles: true }));
      window.dispatchEvent(new MouseEvent("pointerup", { clientX: to.x, clientY: to.y, button: 0, bubbles: true }));
    });
  },
  /** A drag that ends away from where it started (never a click). */
  drag(from: { x: number; y: number }, to: { x: number; y: number }): void {
    act(() => {
      state.props?.onPointerUp?.(
        state.appState.activeTool as never,
        { origin: from, lastCoords: to, drag: { hasOccurred: true }, hit: { element: null } } as never,
      );
    });
  },
  /** Moves a frame the way a finished drag does: changes while the pointer is down, then settles. */
  moveFrame(frameId: string, to: { x: number; y: number }): void {
    act(() => {
      state.appState = { ...state.appState, cursorButton: "down", selectedElementsAreBeingDragged: true };
      state.elements = state.elements.map((element) =>
        element.id === frameId ? { ...element, x: to.x, y: to.y, version: element.version + 1 } : element,
      );
      emit();
      state.appState = { ...state.appState, cursorButton: "up", selectedElementsAreBeingDragged: false };
      emit();
    });
  },
  setViewport(viewport: { scrollX: number; scrollY: number; zoom: number }): void {
    act(() => {
      state.appState = { ...state.appState, scrollX: viewport.scrollX, scrollY: viewport.scrollY, zoom: { value: viewport.zoom } };
      emit();
    });
  },
  /** Applies a user edit to the scene, such as a drawn shape or a deleted frame. */
  editScene(recipe: (elements: readonly MockElement[]) => MockElement[]): void {
    act(() => {
      state.elements = recipe(state.elements);
      emit();
    });
  },
};
