import { useCallback, useEffect, useMemo, useState } from "react";
import type { ProjectStore } from "../core/store";
import type { Project } from "../core/types";
import { CanvasContext, type CanvasContextValue } from "./context";
import { usePanels, useViews, type PanelSide } from "./registry";
import { sampleProject } from "./sample";
import { useProjectSession } from "./session";
import { EmptyState, ErrorState, LoadingState, NoViewsState } from "./States";
import { Toolbar } from "./Toolbar";

type Phase =
  | { kind: "loading" }
  | { kind: "empty"; error: string | null }
  | { kind: "error"; message: string }
  | { kind: "ready"; project: Project };

function message(error: unknown): string {
  return error instanceof Error ? error.message : String(error);
}

/**
 * Opens the newest saved project. An empty store gets the sample project when `seedOnEmpty`
 * is set (the dev app). A store that cannot be read leads to the error state, and nothing is
 * written to it.
 */
async function openInitialProject(store: ProjectStore, seedOnEmpty: boolean): Promise<Phase> {
  try {
    const [newest] = await store.list();
    if (newest === undefined) {
      if (!seedOnEmpty) return { kind: "empty", error: null };
      const sample = sampleProject();
      await store.save(sample);
      return { kind: "ready", project: sample };
    }
    const project = await store.load(newest.id);
    if (project === null) return { kind: "error", message: `Project ${newest.id} is listed but could not be loaded.` };
    return { kind: "ready", project };
  } catch (error) {
    return { kind: "error", message: message(error) };
  }
}

export interface AppProps {
  store: ProjectStore;
  /** Load the sample project into an empty store on start (dev only). */
  seedOnEmpty?: boolean;
}

export function App({ store, seedOnEmpty = false }: AppProps) {
  const [phase, setPhase] = useState<Phase>({ kind: "loading" });

  useEffect(() => {
    let cancelled = false;
    void openInitialProject(store, seedOnEmpty).then((next) => {
      if (!cancelled) setPhase(next);
    });
    return () => {
      cancelled = true;
    };
  }, [store, seedOnEmpty]);

  const loadSample = useCallback(() => {
    const sample = sampleProject();
    store.save(sample).then(
      () => setPhase({ kind: "ready", project: sample }),
      (error: unknown) => setPhase({ kind: "empty", error: message(error) }),
    );
  }, [store]);

  switch (phase.kind) {
    case "loading":
      return <LoadingState />;
    case "empty":
      return <EmptyState onLoadSample={loadSample} error={phase.error} />;
    case "error":
      return <ErrorState message={phase.message} />;
    case "ready":
      return <Workspace key={phase.project.id} store={store} initial={phase.project} />;
  }
}

function PanelColumn({ side }: { side: PanelSide }) {
  const all = usePanels();
  const panels = useMemo(() => all.filter((panel) => (panel.side ?? "right") === side), [all, side]);
  if (panels.length === 0) return <div />;
  return (
    <aside className={`zs-panels zs-panels--${side}`} data-testid={`panels-${side}`}>
      {panels.map(({ id, title, Component }) => (
        <section key={id} className="zs-panel" aria-label={title} data-panel-id={id}>
          <h2 className="zs-panel__title">{title}</h2>
          <div className="zs-panel__body">
            <Component />
          </div>
        </section>
      ))}
    </aside>
  );
}

/** The shell around one open project: toolbar, panels and the active view. */
function Workspace({ store, initial }: { store: ProjectStore; initial: Project }) {
  const { project, updateProject, saveState, saveError } = useProjectSession(store, initial);
  const [focusRequest, setFocusedArtboardId] = useState<string | null>(null);
  // Focus on an artboard that no longer exists reads as no focus.
  const focusedArtboardId = project.artboards.some((artboard) => artboard.id === focusRequest) ? focusRequest : null;

  const views = useViews();
  const [activeViewId, setActiveViewId] = useState<string | null>(null);
  const view = views.find((candidate) => candidate.id === activeViewId) ?? views[0];

  const value = useMemo<CanvasContextValue>(
    () => ({ project, updateProject, focusedArtboardId, setFocusedArtboardId, saveState, saveError }),
    [project, updateProject, focusedArtboardId, saveState, saveError],
  );

  return (
    <CanvasContext.Provider value={value}>
      <div className="zs-shell">
        <Toolbar views={views} activeViewId={view?.id ?? null} onSelectView={setActiveViewId} />
        <PanelColumn side="left" />
        <main className="zs-main" data-view-id={view?.id}>
          {view ? <view.Component /> : <NoViewsState />}
        </main>
        <PanelColumn side="right" />
      </div>
    </CanvasContext.Provider>
  );
}
