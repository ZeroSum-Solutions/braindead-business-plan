import { ID_PATTERN, parseProject } from "./parse";
import type { IsoTimestamp, Project } from "./types";

/**
 * Where projects live. Every adapter validates with `parseProject` on save and on load, so
 * invalid data is never written and a corrupt entry is reported, never silently replaced.
 * Methods return Promises so an IndexedDB or server adapter can replace the C1 ones unchanged.
 */
export interface ProjectStore {
  /**
   * Validates and writes the project. Rejects with a StoreError and writes nothing on failure,
   * including when the entry it would replace is unreadable or holds another project.
   */
  save(project: Project): Promise<void>;
  /** The stored project, or null when no project has this id. Rejects when the entry is unreadable. */
  load(id: string): Promise<Project | null>;
  /** All stored projects, most recently updated first. Rejects when any entry is unreadable. */
  list(): Promise<ProjectSummary[]>;
}

export interface ProjectSummary {
  id: string;
  name: string;
  updatedAt: IsoTimestamp;
}

export class StoreError extends Error {
  constructor(message: string, options?: { cause?: unknown }) {
    super(message, options);
    this.name = "StoreError";
  }
}

/** The subset of the Web Storage API the key-value adapters use. */
export interface KeyValueStorage {
  readonly length: number;
  key(index: number): string | null;
  getItem(key: string): string | null;
  setItem(key: string, value: string): void;
}

export const PROJECT_KEY_PREFIX = "zs.canvas/project/";

export function projectKey(id: string): string {
  return `${PROJECT_KEY_PREFIX}${id}`;
}

function errorMessage(error: unknown): string {
  return error instanceof Error ? error.message : String(error);
}

function isQuotaError(error: unknown): boolean {
  return error instanceof DOMException && (error.name === "QuotaExceededError" || error.code === 22);
}

/**
 * A ProjectStore over any synchronous key-value storage. Each project is one JSON entry under
 * `zs.canvas/project/<id>`. `save` writes synchronously before its Promise settles, so a save
 * started in a `pagehide` handler completes before the page unloads.
 */
export class KeyValueProjectStore implements ProjectStore {
  readonly #storage: KeyValueStorage;

  constructor(storage: KeyValueStorage) {
    this.#storage = storage;
  }

  async save(project: Project): Promise<void> {
    let text: string;
    let id: string;
    try {
      const valid = parseProject(project);
      id = valid.id;
      text = JSON.stringify(valid);
    } catch (error) {
      throw new StoreError(`Project not saved, it is invalid: ${errorMessage(error)}`, { cause: error });
    }
    // Overwrite only a readable entry of this same project: a corrupt entry, another schema or
    // another project's data under this key keeps its bytes, so nothing is lost silently.
    const key = projectKey(id);
    const existing = this.#storage.getItem(key);
    if (existing !== null) {
      const stored = this.#decode(key, existing);
      if (stored.id !== id) throw new StoreError(`Project ${id} not saved: entry ${key} holds project ${stored.id}`);
    }
    try {
      this.#storage.setItem(key, text);
    } catch (error) {
      const reason = isQuotaError(error) ? "browser storage is full" : errorMessage(error);
      throw new StoreError(`Project ${id} not saved: ${reason}`, { cause: error });
    }
  }

  async load(id: string): Promise<Project | null> {
    if (!ID_PATTERN.test(id)) return null;
    const key = projectKey(id);
    const text = this.#storage.getItem(key);
    if (text === null) return null;
    const project = this.#decode(key, text);
    if (project.id !== id) throw new StoreError(`Stored entry ${key} holds project ${project.id}`);
    return project;
  }

  async list(): Promise<ProjectSummary[]> {
    const summaries: ProjectSummary[] = [];
    for (let i = 0; i < this.#storage.length; i++) {
      const key = this.#storage.key(i);
      if (key === null || !key.startsWith(PROJECT_KEY_PREFIX)) continue;
      const text = this.#storage.getItem(key);
      if (text === null) continue;
      const { id, name, updatedAt } = this.#decode(key, text);
      summaries.push({ id, name, updatedAt });
    }
    return summaries.sort((a, b) => b.updatedAt.localeCompare(a.updatedAt) || a.id.localeCompare(b.id));
  }

  #decode(key: string, text: string): Project {
    try {
      return parseProject(JSON.parse(text));
    } catch (error) {
      throw new StoreError(`Stored entry ${key} is unreadable: ${errorMessage(error)}`, { cause: error });
    }
  }
}
