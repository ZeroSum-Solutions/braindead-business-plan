import { parseProject } from "../src/core/parse";
import type { Project } from "../src/core/types";
import fixture from "./fixtures/three-artboards.json";

/** A fresh copy of the three-artboard fixture project. */
export function fixtureProject(): Project {
  return parseProject(structuredClone(fixture));
}

/** The SVG markup inside a snapshot <img> data: URL. */
export function snapshotSvg(img: HTMLImageElement): string {
  const src = img.getAttribute("src") ?? "";
  const prefix = "data:image/svg+xml;charset=utf-8,";
  if (!src.startsWith(prefix)) throw new Error(`not a snapshot data URL: ${src.slice(0, 40)}`);
  return decodeURIComponent(src.slice(prefix.length));
}
