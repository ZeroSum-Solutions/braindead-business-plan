import type { SaveState } from "./context";
import { useCanvas } from "./context";
import { useToolbarItems, type ViewRegistration } from "./registry";

const SAVE_LABEL: Record<SaveState, string> = {
  saved: "Saved",
  pending: "Unsaved",
  saving: "Saving",
  error: "Save failed",
};

function ArrowIcon() {
  return (
    <svg viewBox="0 0 16 16" fill="none" aria-hidden="true">
      <path d="M3 8h10M9 4l4 4-4 4" stroke="currentColor" strokeWidth="1.5" strokeLinecap="square" />
    </svg>
  );
}

export interface ToolbarProps {
  views: readonly ViewRegistration[];
  activeViewId: string | null;
  onSelectView: (viewId: string) => void;
}

/** Floating toolbar: project name, view switch, focus state, save state and registered items. */
export function Toolbar({ views, activeViewId, onSelectView }: ToolbarProps) {
  const { project, focusedArtboardId, setFocusedArtboardId, saveState, saveError } = useCanvas();
  const items = useToolbarItems();
  const focused = project.artboards.find((artboard) => artboard.id === focusedArtboardId) ?? null;

  return (
    <header className="zs-nav" data-testid="toolbar">
      <div className="zs-nav__start">
        <span className="zs-mark" aria-hidden="true" />
        <span className="zs-nav__title" title={project.name}>
          {project.name}
        </span>
      </div>
      <div className="zs-nav__center">
        {views.length > 1 && (
          <nav aria-label="Views" className="zs-nav__center">
            {views.map((view) => (
              <button
                key={view.id}
                type="button"
                className="zs-chip"
                aria-pressed={view.id === activeViewId}
                onClick={() => onSelectView(view.id)}
              >
                {view.title}
              </button>
            ))}
          </nav>
        )}
        {focused ? (
          <span className="zs-chip zs-chip--status" data-testid="focus-status">
            <span className="zs-dot" aria-hidden="true" />
            Live: {focused.name}
          </span>
        ) : (
          <span className="zs-nav__hint">Click an artboard for a live preview</span>
        )}
      </div>
      <div className="zs-nav__end">
        {items.map(({ id, Component }) => (
          <Component key={id} />
        ))}
        <span className="zs-save" data-state={saveState} title={saveError ?? undefined} role="status">
          {SAVE_LABEL[saveState]}
        </span>
        {focused && (
          <button type="button" className="zs-button zs-button--primary" onClick={() => setFocusedArtboardId(null)}>
            Close preview <ArrowIcon />
          </button>
        )}
      </div>
    </header>
  );
}
