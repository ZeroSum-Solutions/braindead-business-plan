import { KeyValueProjectStore, type KeyValueStorage, type ProjectStore } from "./store.ts";

/**
 * Browser adapter: projects survive a reload in `window.localStorage` on this origin.
 *
 * Why localStorage (C1): writes are synchronous, so the `pagehide` flush always lands; the test
 * environment (jsdom) has it without an extra dependency; C1 projects are small text. The store
 * interface is async, so an IndexedDB adapter can replace this one when assets need more room.
 */
export function createLocalProjectStore(storage: KeyValueStorage = window.localStorage): ProjectStore {
  return new KeyValueProjectStore(storage);
}
