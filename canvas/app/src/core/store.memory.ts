import { KeyValueProjectStore, type KeyValueStorage, type ProjectStore } from "./store.ts";

/** A Map-backed KeyValueStorage. Entries are JSON strings, so stored projects never alias live objects. */
export class MemoryStorage implements KeyValueStorage {
  readonly #entries: Map<string, string>;

  constructor(entries: Map<string, string> = new Map()) {
    this.#entries = entries;
  }

  get length(): number {
    return this.#entries.size;
  }

  key(index: number): string | null {
    return [...this.#entries.keys()][index] ?? null;
  }

  getItem(key: string): string | null {
    return this.#entries.get(key) ?? null;
  }

  setItem(key: string, value: string): void {
    this.#entries.set(key, value);
  }
}

/**
 * In-memory adapter for tests and tools. Pass the same `MemoryStorage` to two stores to model a
 * reload; a fresh store with no argument starts empty.
 */
export function createMemoryProjectStore(storage: MemoryStorage = new MemoryStorage()): ProjectStore {
  return new KeyValueProjectStore(storage);
}
