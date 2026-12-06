import { useCallback, useEffect, useRef, useState } from "react";
import { parseProject } from "../core/parse";
import { nowIso } from "../core/project";
import type { ProjectStore } from "../core/store";
import type { Project } from "../core/types";
import type { SaveState } from "./context";

/** Delay between the last change and the save. */
export const SAVE_DELAY_MS = 250;

export interface ProjectSession {
  project: Project;
  updateProject: (recipe: (project: Project) => Project) => void;
  saveState: SaveState;
  saveError: string | null;
  /** Saves pending changes now. */
  flush: () => Promise<void>;
}

function message(error: unknown): string {
  return error instanceof Error ? error.message : String(error);
}

/**
 * Holds the open project and saves it: after SAVE_DELAY_MS of quiet, and at once when the page
 * hides or the session unmounts. The local adapter writes synchronously inside save(), so the
 * flush on `pagehide` lands before the page goes.
 */
export function useProjectSession(store: ProjectStore, initial: Project, delayMs = SAVE_DELAY_MS): ProjectSession {
  const [project, setProject] = useState(initial);
  const [saveState, setSaveState] = useState<SaveState>("saved");
  const [saveError, setSaveError] = useState<string | null>(null);
  const latest = useRef(initial);
  const dirty = useRef(false);
  const generation = useRef(0);
  const timer = useRef<ReturnType<typeof setTimeout> | undefined>(undefined);

  const flush = useCallback((): Promise<void> => {
    clearTimeout(timer.current);
    timer.current = undefined;
    if (!dirty.current) return Promise.resolve();
    dirty.current = false;
    const current = ++generation.current;
    setSaveState("saving");
    return store.save(latest.current).then(
      () => {
        if (generation.current !== current || dirty.current) return;
        setSaveState("saved");
        setSaveError(null);
      },
      (error: unknown) => {
        dirty.current = true;
        if (generation.current !== current) return;
        setSaveState("error");
        setSaveError(message(error));
      },
    );
  }, [store]);

  const updateProject = useCallback(
    (recipe: (project: Project) => Project) => {
      const next = { ...recipe(latest.current), updatedAt: nowIso() };
      parseProject(next); // throws on an invalid project; nothing changes
      latest.current = next;
      dirty.current = true;
      setProject(next);
      setSaveState("pending");
      clearTimeout(timer.current);
      timer.current = setTimeout(() => void flush(), delayMs);
    },
    [delayMs, flush],
  );

  useEffect(() => {
    const onPageHide = () => void flush();
    const onVisibility = () => {
      if (document.visibilityState === "hidden") void flush();
    };
    window.addEventListener("pagehide", onPageHide);
    document.addEventListener("visibilitychange", onVisibility);
    return () => {
      window.removeEventListener("pagehide", onPageHide);
      document.removeEventListener("visibilitychange", onVisibility);
      void flush();
    };
  }, [flush]);

  return { project, updateProject, saveState, saveError, flush };
}
