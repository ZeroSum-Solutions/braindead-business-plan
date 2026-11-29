import { useEffect, useMemo, useSyncExternalStore } from "react";
import { assetRefsInHtml } from "../core/assetRef";
import type { Asset } from "../core/types";

/**
 * Asset resolution for artboard HTML (C5). Artboard HTML names assets as `asset:<assetId>`
 * (src/core/assetRef.ts). At render time the preview layer asks the registered resolvers for each
 * referenced asset's bytes as a data: URL and passes the results to the sanitiser, which swaps
 * them into URL attributes and CSS url() values on the parsed DOM and checks each one against its
 * allowlist (sanitize.ts). Resolved URLs live only in memory: the stored HTML keeps `asset:<id>`.
 *
 * An asset whose uri is already a data: URL resolves to itself. Anything else needs a resolver,
 * for example ZAB-24's, which fetches Mish outputs (`mish:` uris) through the app's own server.
 * An unknown, unresolved or failed reference renders blank.
 */

export interface AssetResolver {
  /** Unique id, for example "mish". */
  id: string;
  /**
   * The asset's bytes as a data: URL, or null when this resolver does not handle the asset.
   * Resolvers are asked in registration order; the first non-null answer wins. `signal` aborts
   * when the answer is no longer needed.
   */
  resolve(asset: Asset, signal: AbortSignal): Promise<string | null>;
}

/** Longest data: URL a resolver may return (characters). */
export const MAX_RESOLVED_URL_LENGTH = 16 * 1024 * 1024;
/** Resolved assets kept in memory. */
const CACHE_LIMIT = 128;

/**
 * An image, video, audio or font data: URL whose body holds only base64 or percent-encoding
 * characters, so it cannot end a quoted attribute or a CSS url("...") early.
 */
const RESOLVED_DATA_URL =
  /^data:(?:image\/(?:png|jpeg|gif|webp|avif|bmp|svg\+xml)|video\/(?:mp4|webm|ogg)|audio\/(?:mpeg|mp4|ogg|wav|webm)|font\/(?:woff2?|ttf|otf))(?:;[A-Za-z0-9=._-]+)*,[A-Za-z0-9+/=%._~-]*$/i;

export function isResolvedDataUrl(value: unknown): value is string {
  return typeof value === "string" && value.length <= MAX_RESOLVED_URL_LENGTH && RESOLVED_DATA_URL.test(value);
}

/** What the renderers need: the URL for each resolved asset id, and a key that changes with it. */
export interface ResolvedAssets {
  urls: ReadonlyMap<string, string>;
  /** Empty when the HTML references no assets. Part of the snapshot cache key. */
  key: string;
}

export const NO_ASSETS: ResolvedAssets = { urls: new Map(), key: "" };

type Entry =
  | { status: "pending"; controller: AbortController }
  | { status: "ready"; url: string; token: number }
  | { status: "missing" };

function entryKey(asset: Asset): string {
  return `${asset.id}\u0000${asset.uri}`;
}

/** Resolvers plus an in-memory cache of their answers, keyed by asset id and uri. */
export class AssetUrlCache {
  #resolvers: readonly AssetResolver[] = [];
  readonly #entries = new Map<string, Entry>();
  readonly #listeners = new Set<() => void>();
  /** A token per data: uri seen, so the resolution key changes when an asset's bytes change. */
  readonly #dataTokens = new Map<string, number>();
  #version = 0;
  #nextToken = 1;

  readonly subscribe = (listener: () => void): (() => void) => {
    this.#listeners.add(listener);
    return () => this.#listeners.delete(listener);
  };

  readonly getVersion = (): number => this.#version;

  #changed(): void {
    this.#version++;
    for (const listener of this.#listeners) listener();
  }

  register(resolver: AssetResolver): () => void {
    if (this.#resolvers.some((existing) => existing.id === resolver.id)) {
      throw new Error(`asset resolver "${resolver.id}" is already registered`);
    }
    this.#resolvers = [...this.#resolvers, resolver];
    this.#retryMissing();
    return () => {
      this.#resolvers = this.#resolvers.filter((existing) => existing !== resolver);
    };
  }

  /** Forget answers of "nothing", so a newly registered resolver gets asked. */
  #retryMissing(): void {
    let changed = false;
    for (const [key, entry] of this.#entries) {
      if (entry.status === "missing") {
        this.#entries.delete(key);
        changed = true;
      }
    }
    if (changed) this.#changed();
  }

  /** Starts resolving every asset that has no answer yet. */
  request(assets: readonly Asset[]): void {
    for (const asset of assets) {
      if (asset.uri.startsWith("data:") || this.#entries.has(entryKey(asset))) continue;
      void this.#resolve(asset);
    }
  }

  async #resolve(asset: Asset): Promise<void> {
    const key = entryKey(asset);
    const controller = new AbortController();
    this.#entries.set(key, { status: "pending", controller });
    this.#trim();
    let url: string | null = null;
    for (const resolver of this.#resolvers) {
      try {
        const answer = await resolver.resolve(asset, controller.signal);
        if (answer !== null) {
          url = isResolvedDataUrl(answer) ? answer : null;
          break;
        }
      } catch {
        // A failing resolver counts as "nothing"; the next one may still answer.
      }
      if (controller.signal.aborted) return;
    }
    if (controller.signal.aborted || this.#entries.get(key)?.status !== "pending") return;
    this.#entries.set(key, url === null ? { status: "missing" } : { status: "ready", url, token: this.#nextToken++ });
    this.#changed();
  }

  #trim(): void {
    while (this.#entries.size > CACHE_LIMIT) {
      const [oldest, entry] = this.#entries.entries().next().value ?? [];
      if (oldest === undefined) break;
      if (entry?.status === "pending") entry.controller.abort();
      this.#entries.delete(oldest);
    }
  }

  /** The resolved URLs for these assets as far as they are known now. */
  lookup(assets: readonly Asset[]): ResolvedAssets {
    if (assets.length === 0) return NO_ASSETS;
    const urls = new Map<string, string>();
    const parts: string[] = [];
    for (const asset of assets) {
      if (asset.uri.startsWith("data:")) {
        const ok = isResolvedDataUrl(asset.uri);
        if (ok) urls.set(asset.id, asset.uri);
        parts.push(`${asset.id}=${ok ? `d${this.#dataToken(asset.uri)}` : "-"}`);
        continue;
      }
      const entry = this.#entries.get(entryKey(asset));
      if (entry?.status === "ready") urls.set(asset.id, entry.url);
      parts.push(`${asset.id}=${entry?.status === "ready" ? entry.token : "-"}`);
    }
    return { urls, key: parts.join(",") };
  }

  #dataToken(uri: string): number {
    let token = this.#dataTokens.get(uri);
    if (token === undefined) {
      token = this.#nextToken++;
      this.#dataTokens.set(uri, token);
      while (this.#dataTokens.size > CACHE_LIMIT) {
        const oldest = this.#dataTokens.keys().next().value;
        if (oldest === undefined) break;
        this.#dataTokens.delete(oldest);
      }
    }
    return token;
  }

  /** Drops every answer and aborts pending work (tests, project switch). Resolvers stay. */
  clear(): void {
    for (const entry of this.#entries.values()) if (entry.status === "pending") entry.controller.abort();
    this.#entries.clear();
    this.#dataTokens.clear();
    this.#changed();
  }
}

/** The app-wide resolver registry and cache. */
export const assetUrlCache = new AssetUrlCache();

/**
 * Registers a resolver for `asset:` references. Call it from a feature's register.ts(x); it
 * returns a function that unregisters. See AssetResolver.
 */
export function registerAssetResolver(resolver: AssetResolver): () => void {
  return assetUrlCache.register(resolver);
}

/**
 * The resolved assets one artboard's HTML references. Re-renders when an answer arrives, so a
 * snapshot or preview first renders the reference blank, then with the asset.
 */
export function useResolvedAssets(html: string, assets: readonly Asset[], cache: AssetUrlCache = assetUrlCache): ResolvedAssets {
  const version = useSyncExternalStore(cache.subscribe, cache.getVersion);
  const wanted = useMemo(() => {
    const refs = assetRefsInHtml(html);
    if (refs.length === 0) return [];
    const byId = new Map(assets.map((asset) => [asset.id, asset]));
    return refs.flatMap((assetId) => byId.get(assetId) ?? []);
  }, [html, assets]);
  useEffect(() => {
    cache.request(wanted);
  }, [cache, wanted, version]);
  const current = cache.lookup(wanted);
  // Keep the same object while the key is unchanged, so memoised renderers do not rebuild.
  return useMemo(() => current, [current.key]); // `current` is new each render; its key says when it changed
}
