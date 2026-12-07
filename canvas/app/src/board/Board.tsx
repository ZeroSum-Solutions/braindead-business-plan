import { CaptureUpdateAction, Excalidraw, convertToExcalidrawElements, newElementWith } from "@excalidraw/excalidraw";
import type { ExcalidrawElement, ExcalidrawFrameElement } from "@excalidraw/excalidraw/element/types";
import type {
  AppState,
  ExcalidrawImperativeAPI,
  ExcalidrawInitialDataState,
  ExcalidrawProps,
  PointerDownState,
} from "@excalidraw/excalidraw/types";
import "@excalidraw/excalidraw/index.css";
import {
  useCallback,
  useEffect,
  useLayoutEffect,
  useMemo,
  useRef,
  useState,
  type CSSProperties,
  type PointerEvent as ReactPointerEvent,
  type ReactNode,
} from "react";
import { flushSync } from "react-dom";
import type { Artboard, BoardPosition, BoardState, Project } from "../core/types";
import { ArtboardPreview } from "../preview/ArtboardPreview";
import { ArtboardSnapshot } from "../preview/ArtboardSnapshot";
import {
  artboardIdOfElement,
  byStackingOrder,
  frameIdFor,
  hitTest,
  layoutPositions,
  planReconcile,
  positionOf,
  positionsFromScene,
  samePositions,
  viewportToScene,
  type Positions,
} from "./scene";
import "./board.css";

export interface BoardProps {
  project: Project;
  /** The focused artboard, which shows a live preview, or null for none. */
  focusedArtboardId: string | null;
  onFocusChange: (artboardId: string | null) => void;
  /** Called when frames settle in new positions (after a drag, resize or nudge). */
  onBoardChange: (board: BoardState) => void;
}

interface Viewport {
  scrollX: number;
  scrollY: number;
  zoom: number;
}

const UI_OPTIONS: ExcalidrawProps["UIOptions"] = {
  canvasActions: {
    changeViewBackgroundColor: false,
    clearCanvas: false,
    export: false,
    loadScene: false,
    saveAsImage: false,
    saveToActiveFile: false,
    toggleTheme: false,
  },
  tools: { image: false },
};

/** The only Excalidraw tools the board allows. Any other tool switches back to selection. */
const ALLOWED_TOOLS = new Set(["selection", "hand"]);
/** A pointer that moves less than this (screen pixels) between down and up is a click. */
const CLICK_SLOP_PX = 4;
/** Share of the viewport the board fills when it fits the artboards. */
const FIT_ZOOM_FACTOR = 0.78;

function frameSkeleton(artboardId: string, name: string, position: BoardPosition) {
  return {
    type: "frame" as const,
    id: frameIdFor(artboardId),
    x: position.x,
    y: position.y,
    width: position.w,
    height: position.h,
    name,
    children: [],
    customData: { artboardId },
  };
}

interface FrameItem {
  artboardId: string;
  name: string;
  position: BoardPosition;
}

/** Excalidraw frame elements for artboards, at exactly the given positions. */
function createFrames(items: readonly FrameItem[]): ExcalidrawElement[] {
  const byFrameId = new Map(items.map((item) => [frameIdFor(item.artboardId), item]));
  const converted = convertToExcalidrawElements(
    items.map((item) => frameSkeleton(item.artboardId, item.name, item.position)),
    { regenerateIds: false },
  );
  // convertToExcalidrawElements reads a 0 coordinate as "unset" and moves the frame by its 10px
  // padding. Set the geometry again so every frame lands on its stored position.
  return converted.map((element) => {
    const item = byFrameId.get(element.id);
    if (item === undefined) return element;
    const { x, y, w, h } = item.position;
    return newElementWith(element, { x, y, width: w, height: h });
  });
}

/** True when no pointer, drawing, text or frame-name edit is in progress. */
function isIdle(appState: AppState): boolean {
  return (
    appState.cursorButton === "up" &&
    appState.newElement === null &&
    appState.editingTextElement === null &&
    appState.editingFrame === null &&
    appState.resizingElement === null &&
    !appState.selectedElementsAreBeingDragged
  );
}

function ArtboardSlot({
  artboard,
  position,
  live,
  children,
}: {
  artboard: Artboard;
  position: BoardPosition;
  live: boolean;
  children: ReactNode;
}) {
  const scale = Math.min(position.w / artboard.width, position.h / artboard.height);
  return (
    <div
      className={live ? "zs-slot zs-slot--live" : "zs-slot"}
      data-testid="artboard-slot"
      data-artboard-id={artboard.id}
      style={{ left: position.x, top: position.y, width: position.w, height: position.h }}
    >
      <div
        className="zs-slot__content"
        style={{ width: artboard.width, height: artboard.height, transform: `scale(${scale})` }}
      >
        {children}
      </div>
      {live && (
        <span className="zs-slot__tag" aria-hidden="true">
          Live
        </span>
      )}
    </div>
  );
}

/**
 * The C1 board: an Excalidraw view with one frame per artboard. Inactive artboards show a
 * snapshot image under the Excalidraw canvas; the focused artboard shows one sandboxed live
 * preview above it. Both overlays follow the Excalidraw viewport (scroll and zoom).
 *
 * Focus: a click on an artboard focuses it; a click on empty board or Escape clears focus.
 * Positions: frames move and resize in Excalidraw; settled positions go to `onBoardChange`.
 * While the board is mounted the scene owns the positions of existing artboards.
 */
export function Board({ project, focusedArtboardId, onFocusChange, onBoardChange }: BoardProps) {
  const { artboards } = project;
  const artboardIds = useMemo(() => new Set(artboards.map((artboard) => artboard.id)), [artboards]);

  const [initialPositions] = useState(() => layoutPositions(artboards, project.board.positions));
  const [initialData] = useState<ExcalidrawInitialDataState>(() => ({
    elements: createFrames(
      byStackingOrder(artboards, initialPositions).map((artboard) => ({
        artboardId: artboard.id,
        name: artboard.name,
        position: positionOf(initialPositions, artboard.id) as BoardPosition,
      })),
    ),
    appState: { viewBackgroundColor: "transparent" },
    scrollToContent: true,
  }));

  const [positions, setPositions] = useState<Positions>(initialPositions);
  const [viewport, setViewport] = useState<Viewport>({ scrollX: 0, scrollY: 0, zoom: 1 });

  const apiRef = useRef<ExcalidrawImperativeAPI | null>(null);
  const positionsRef = useRef<Positions>(initialPositions);
  const reportedRef = useRef<Positions>(project.board.positions);
  const viewportRef = useRef<Viewport>(viewport);
  const fittedRef = useRef(false);
  const reconcileTimer = useRef<ReturnType<typeof setTimeout> | undefined>(undefined);
  const latest = useRef({ project, artboardIds, focusedArtboardId, onFocusChange, onBoardChange });
  useLayoutEffect(() => {
    latest.current = { project, artboardIds, focusedArtboardId, onFocusChange, onBoardChange };
  });

  const fit = useCallback(() => {
    apiRef.current?.scrollToContent(undefined, { fitToViewport: true, viewportZoomFactor: FIT_ZOOM_FACTOR, animate: false });
  }, []);

  /** Brings the scene back to one named frame per artboard (see planReconcile). */
  const reconcile = useCallback(() => {
    const api = apiRef.current;
    if (api === null || !isIdle(api.getAppState())) return;
    const { project: current } = latest.current;
    const elements = api.getSceneElementsIncludingDeleted();
    const known = { ...layoutPositions(current.artboards, current.board.positions), ...positionsRef.current };
    const plan = planReconcile(elements, current.artboards, known);
    if (plan === null) return;
    const removed = new Set(plan.remove);
    const updates = new Map(plan.update.map((update) => [update.elementId, update]));
    const next: ExcalidrawElement[] = elements.map((element) => {
      if (removed.has(element.id)) return newElementWith(element, { isDeleted: true });
      const update = updates.get(element.id);
      if (update === undefined) return element;
      return newElementWith(element as ExcalidrawFrameElement, { isDeleted: false, name: update.name });
    });
    const created = createFrames(plan.create);
    api.updateScene({ elements: [...next, ...created], captureUpdate: CaptureUpdateAction.NEVER });
  }, []);

  const scheduleReconcile = useCallback(() => {
    if (reconcileTimer.current !== undefined) return;
    reconcileTimer.current = setTimeout(() => {
      reconcileTimer.current = undefined;
      reconcile();
    }, 0);
  }, [reconcile]);

  useEffect(
    () => () => {
      clearTimeout(reconcileTimer.current);
      // StrictMode runs this cleanup and mounts again; a stale id would block every later reconcile.
      reconcileTimer.current = undefined;
    },
    [],
  );

  // Artboards added, removed or renamed outside the board reach the scene here.
  useEffect(() => {
    scheduleReconcile();
  }, [artboards, scheduleReconcile]);

  const handleChange = useCallback<NonNullable<ExcalidrawProps["onChange"]>>(
    (elements, appState) => {
      const api = apiRef.current;
      if (api !== null && !ALLOWED_TOOLS.has(appState.activeTool.type)) api.setActiveTool({ type: "selection" });

      const nextViewport = { scrollX: appState.scrollX, scrollY: appState.scrollY, zoom: appState.zoom.value };
      const previous = viewportRef.current;
      if (previous.scrollX !== nextViewport.scrollX || previous.scrollY !== nextViewport.scrollY || previous.zoom !== nextViewport.zoom) {
        viewportRef.current = nextViewport;
        setViewport(nextViewport);
      }

      const { artboardIds: ids, onBoardChange: report } = latest.current;
      const scene = positionsFromScene(elements, ids);
      if (!samePositions(scene, positionsRef.current)) {
        positionsRef.current = scene;
        setPositions(scene);
      }

      if (isIdle(appState)) {
        if (Object.keys(scene).length === ids.size && !samePositions(scene, reportedRef.current)) {
          reportedRef.current = scene;
          report({ positions: scene });
        }
        scheduleReconcile();
      }

      if (!fittedRef.current && elements.some((element) => !element.isDeleted)) {
        fittedRef.current = true;
        setTimeout(fit, 0);
      }
    },
    [fit, scheduleReconcile],
  );

  const handlePointerUp = useCallback<NonNullable<ExcalidrawProps["onPointerUp"]>>(
    (activeTool, state: PointerDownState) => {
      if (activeTool.type !== "selection") return;
      const zoom = viewportRef.current.zoom;
      const moved = Math.hypot(state.lastCoords.x - state.origin.x, state.lastCoords.y - state.origin.y) * zoom;
      if (state.drag.hasOccurred || moved > CLICK_SLOP_PX) return;
      const hitElement = state.hit.element;
      const hitId = hitElement ? artboardIdOfElement(hitElement) : null;
      const target = hitId !== null && positionOf(positionsRef.current, hitId) ? hitId : hitTest(positionsRef.current, state.origin);
      latest.current.onFocusChange(target);
    },
    [],
  );

  /**
   * Excalidraw hits an empty frame only on its edge and name, but a selected element on its whole
   * box. Selecting the artboard under the pointer before Excalidraw sees the pointerdown lets a
   * drag anywhere on an artboard move its frame.
   */
  /** The board point under a pointer event, from Excalidraw's current viewport. */
  const scenePoint = useCallback((event: { clientX: number; clientY: number }) => {
    const appState = apiRef.current?.getAppState();
    if (appState === undefined) return null;
    return viewportToScene(event, {
      offsetLeft: appState.offsetLeft,
      offsetTop: appState.offsetTop,
      scrollX: appState.scrollX,
      scrollY: appState.scrollY,
      zoom: appState.zoom.value,
    });
  }, []);

  /** Where a primary press began under the hand tool; see the pointerup effect below. */
  const handPress = useRef<{ x: number; y: number } | null>(null);

  const handlePointerDownCapture = useCallback((event: ReactPointerEvent<HTMLDivElement>) => {
    const api = apiRef.current;
    if (api === null || event.button !== 0 || event.shiftKey || event.altKey || event.ctrlKey || event.metaKey) return;
    if (!(event.target instanceof HTMLCanvasElement)) return;
    const appState = api.getAppState();
    if (appState.activeTool.type === "hand") {
      handPress.current = { x: event.clientX, y: event.clientY };
      return;
    }
    if (appState.activeTool.type !== "selection") return;
    const point = scenePoint(event);
    if (point === null) return;
    const artboardId = hitTest(positionsRef.current, point);
    if (artboardId === null) return;
    const frameId = frameIdFor(artboardId);
    if (appState.selectedElementIds[frameId]) return;
    flushSync(() => {
      api.updateScene({ appState: { selectedElementIds: { [frameId]: true } }, captureUpdate: CaptureUpdateAction.NEVER });
    });
  }, [scenePoint]);

  /**
   * With the hand tool Excalidraw pans through its own pointer handlers and never calls
   * `onPointerUp`, so a click that does not move is detected here: it focuses the artboard under
   * the pointer or, on empty board, clears focus, as a click does with the selection tool.
   */
  useEffect(() => {
    const onPointerUp = (event: PointerEvent) => {
      const press = handPress.current;
      handPress.current = null;
      if (press === null || Math.hypot(event.clientX - press.x, event.clientY - press.y) > CLICK_SLOP_PX) return;
      const point = scenePoint(event);
      if (point !== null) latest.current.onFocusChange(hitTest(positionsRef.current, point));
    };
    window.addEventListener("pointerup", onPointerUp, true);
    return () => window.removeEventListener("pointerup", onPointerUp, true);
  }, [scenePoint]);

  useEffect(() => {
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key === "Escape" && latest.current.focusedArtboardId !== null) latest.current.onFocusChange(null);
    };
    window.addEventListener("keydown", onKeyDown, true);
    return () => window.removeEventListener("keydown", onKeyDown, true);
  }, []);

  /**
   * Key events inside the preview iframe never reach this window, so Escape would stop working
   * after a click in the preview. When focus enters the iframe, take it back to the board. The
   * preview's form fields then take no typing, which is fine for C1 (no scripts run there).
   */
  const rootRef = useRef<HTMLDivElement | null>(null);
  useEffect(() => {
    const reclaim = () => {
      const active = document.activeElement;
      if (!(active instanceof HTMLIFrameElement) || !rootRef.current?.contains(active)) return;
      // Excalidraw's own container takes the keyboard (handleKeyboardGlobally is off), so focus
      // it, not the wrapper: arrow keys and tool shortcuts keep working after Escape.
      (rootRef.current.querySelector<HTMLElement>(".excalidraw-container") ?? rootRef.current).focus({ preventScroll: true });
    };
    // focusin covers browsers that fire it on the iframe element; window blur covers the rest.
    const root = rootRef.current;
    const onBlur = () => setTimeout(reclaim, 0);
    root?.addEventListener("focusin", reclaim);
    window.addEventListener("blur", onBlur);
    return () => {
      root?.removeEventListener("focusin", reclaim);
      window.removeEventListener("blur", onBlur);
    };
  }, []);

  const focused = artboards.find((artboard) => artboard.id === focusedArtboardId) ?? null;
  const focusedPosition = focused ? positionOf(positions, focused.id) : undefined;
  const layerStyle = {
    transform: `scale(${viewport.zoom}) translate(${viewport.scrollX}px, ${viewport.scrollY}px)`,
    "--zs-zoom": viewport.zoom,
  } as CSSProperties;

  return (
    <div className="zs-board" data-testid="board" ref={rootRef} tabIndex={-1}>
      <div className="zs-board__layer zs-board__layer--snapshots" style={layerStyle}>
        {byStackingOrder(artboards, positions).map((artboard) => {
          const position = positionOf(positions, artboard.id);
          if (position === undefined || artboard.id === focused?.id) return null;
          return (
            <ArtboardSlot key={artboard.id} artboard={artboard} position={position} live={false}>
              <ArtboardSnapshot artboard={artboard} />
            </ArtboardSlot>
          );
        })}
      </div>
      <div className="zs-board__excalidraw" onPointerDownCapture={handlePointerDownCapture}>
        <Excalidraw
          excalidrawAPI={(api) => {
            apiRef.current = api;
          }}
          initialData={initialData}
          theme="dark"
          UIOptions={UI_OPTIONS}
          onChange={handleChange}
          onPointerUp={handlePointerUp}
          onPaste={() => false}
          validateEmbeddable={false}
          aiEnabled={false}
          handleKeyboardGlobally={false}
          autoFocus
        />
      </div>
      <div className="zs-board__layer zs-board__layer--live" style={layerStyle}>
        {focused && focusedPosition && (
          <ArtboardSlot key={focused.id} artboard={focused} position={focusedPosition} live>
            <ArtboardPreview artboard={focused} />
          </ArtboardSlot>
        )}
      </div>
      <div className="zs-board__controls">
        <button type="button" className="zs-chip" onClick={fit}>
          Fit board
        </button>
      </div>
    </div>
  );
}
