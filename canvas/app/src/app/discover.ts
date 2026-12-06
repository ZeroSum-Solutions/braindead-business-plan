/**
 * Feature discovery. Every `src/<feature>/register.ts` or `register.tsx` is imported here, once,
 * before the first render; importing it registers the feature's views, panels and toolbar items.
 * A new slice adds its own register module and needs no edit to the shell.
 */
const modules = import.meta.glob(["../*/register.ts", "../*/register.tsx"], { eager: true });

/** The register modules that were found, for diagnostics and tests. */
export const discoveredFeatures: readonly string[] = Object.keys(modules).sort();
