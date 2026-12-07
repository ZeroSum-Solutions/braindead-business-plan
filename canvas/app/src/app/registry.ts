import { useSyncExternalStore, type ComponentType } from "react";

/**
 * Mount points for UI added by later slices (ZAB-23, ZAB-24, ZAB-26a) without editing the shell.
 * A feature module `src/<feature>/register.ts(x)` calls these at import time; `discover.ts`
 * imports every such module before the first render. Registered components read the open
 * project with `useCanvas()` (see context.tsx). Each call returns a function that unregisters.
 */

export type PanelSide = "left" | "right";

export interface PanelRegistration {
  /** Unique id, for example "assets". */
  id: string;
  title: string;
  /** Default "right". */
  side?: PanelSide;
  /** Lower comes first. Default 100. */
  order?: number;
  Component: ComponentType;
}

export interface ViewRegistration {
  /** Unique id, for example "board" or "flow". */
  id: string;
  title: string;
  /** Lower comes first; the first view opens by default. Default 100. */
  order?: number;
  Component: ComponentType;
}

export interface ToolbarItemRegistration {
  id: string;
  /** Lower comes first. Default 100. */
  order?: number;
  Component: ComponentType;
}

export type Unregister = () => void;

const REGISTRATION_ID = /^[a-z0-9][a-z0-9._-]{0,63}$/;
const DEFAULT_ORDER = 100;

class Slot<T extends { id: string; order?: number }> {
  #items: readonly T[] = [];
  readonly #listeners = new Set<() => void>();
  readonly #kind: string;

  constructor(kind: string) {
    this.#kind = kind;
  }

  register(item: T): Unregister {
    if (!REGISTRATION_ID.test(item.id)) throw new Error(`${this.#kind} id "${item.id}" must match ${REGISTRATION_ID}`);
    if (this.#items.some((existing) => existing.id === item.id)) {
      throw new Error(`${this.#kind} "${item.id}" is already registered`);
    }
    this.#items = [...this.#items, item].sort(
      (a, b) => (a.order ?? DEFAULT_ORDER) - (b.order ?? DEFAULT_ORDER) || a.id.localeCompare(b.id),
    );
    this.#emit();
    let active = true;
    return () => {
      if (!active) return;
      active = false;
      this.#items = this.#items.filter((existing) => existing !== item);
      this.#emit();
    };
  }

  readonly subscribe = (listener: () => void): (() => void) => {
    this.#listeners.add(listener);
    return () => this.#listeners.delete(listener);
  };

  readonly getSnapshot = (): readonly T[] => this.#items;

  #emit(): void {
    for (const listener of [...this.#listeners]) listener();
  }
}

const panels = new Slot<PanelRegistration>("Panel");
const views = new Slot<ViewRegistration>("View");
const toolbarItems = new Slot<ToolbarItemRegistration>("Toolbar item");

/** Adds a panel beside the active view. */
export function registerPanel(panel: PanelRegistration): Unregister {
  return panels.register(panel);
}

/** Adds a main view (the board is view "board", order 0). */
export function registerView(view: ViewRegistration): Unregister {
  return views.register(view);
}

/** Adds a control to the right end of the toolbar. */
export function registerToolbarItem(item: ToolbarItemRegistration): Unregister {
  return toolbarItems.register(item);
}

export function getPanels(): readonly PanelRegistration[] {
  return panels.getSnapshot();
}

export function getViews(): readonly ViewRegistration[] {
  return views.getSnapshot();
}

export function getToolbarItems(): readonly ToolbarItemRegistration[] {
  return toolbarItems.getSnapshot();
}

export function usePanels(): readonly PanelRegistration[] {
  return useSyncExternalStore(panels.subscribe, panels.getSnapshot, panels.getSnapshot);
}

export function useViews(): readonly ViewRegistration[] {
  return useSyncExternalStore(views.subscribe, views.getSnapshot, views.getSnapshot);
}

export function useToolbarItems(): readonly ToolbarItemRegistration[] {
  return useSyncExternalStore(toolbarItems.subscribe, toolbarItems.getSnapshot, toolbarItems.getSnapshot);
}
