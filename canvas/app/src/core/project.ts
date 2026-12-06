import type { Artboard, Project } from "./types.ts";

/** The current time as an ISO 8601 UTC timestamp. */
export function nowIso(): string {
  return new Date().toISOString();
}

/**
 * Returns a copy of `project` with one artboard changed by `recipe`. It bumps the artboard's
 * revision, which invalidates its cached snapshot. Throws when no artboard has this id.
 */
export function updateArtboard(
  project: Project,
  artboardId: string,
  recipe: (artboard: Artboard) => Omit<Artboard, "id" | "revision">,
): Project {
  const index = project.artboards.findIndex((artboard) => artboard.id === artboardId);
  const current = project.artboards[index];
  if (current === undefined) throw new Error(`No artboard ${artboardId} in project ${project.id}`);
  const next: Artboard = { ...recipe(current), id: current.id, revision: current.revision + 1 };
  const artboards = project.artboards.with(index, next);
  return { ...project, artboards };
}
