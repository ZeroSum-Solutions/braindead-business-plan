import { parseProject } from "../core/parse";
import type { Project } from "../core/types";
import fixture from "../../tests/fixtures/three-artboards.json";

/** The invented three-artboard sample project (tests/fixtures/three-artboards.json). */
export function sampleProject(): Project {
  return parseProject(fixture);
}
