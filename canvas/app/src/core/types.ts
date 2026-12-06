/**
 * Shared project types for the canvas app (schema "zs.canvas.project/1").
 *
 * This file is the contract between C1 and the wave 2 slices (ZAB-23, ZAB-24, ZAB-26a).
 * Changes are append-only: add optional fields or new union members; never rename, remove or
 * narrow an existing field. A breaking change needs a new schema string and a migration.
 */

export const PROJECT_SCHEMA = "zs.canvas.project/1";

/** Plain JSON data, used for open-ended bags such as flow node data. */
export type JsonValue = null | boolean | number | string | JsonValue[] | { [key: string]: JsonValue };

/** An ISO 8601 UTC timestamp, for example "2026-11-28T00:00:00.000Z". */
export type IsoTimestamp = string;

export interface Project {
  schema: typeof PROJECT_SCHEMA;
  id: string;
  name: string;
  createdAt: IsoTimestamp;
  updatedAt: IsoTimestamp;
  artboards: Artboard[];
  /** Board (Excalidraw) layout. Stored apart from the flow graph. */
  board: BoardState;
  /** Flow (dependency) graph. C1 writes no flow data; ZAB-24 fills it. A populated flow parses. */
  flow: FlowState;
  assets: Asset[];
  jobs: Job[];
  versions: Version[];
}

export type ArtboardKind = "web" | "ad" | "social" | "storyboard";

export interface Artboard {
  id: string;
  name: string;
  kind: ArtboardKind;
  /** Native size in CSS pixels. The content renders at this size and scales to its board frame. */
  width: number;
  height: number;
  /** Untrusted HTML. It renders only in a sandboxed preview or a sanitised snapshot. */
  content: { html: string };
  /**
   * Bumped on every change to `content`, `width` or `height`. Snapshots are cached by
   * artboard id and revision, so a change without a bump shows a stale snapshot.
   */
  revision: number;
  /** Assets this artboard uses (ids into `Project.assets`). */
  assetIds?: string[];
}

/** Where one artboard's frame sits on the board, in board (scene) units. */
export interface BoardPosition {
  x: number;
  y: number;
  /** Frame size on the board. The content keeps its aspect ratio inside it. */
  w: number;
  h: number;
  /** Stacking order; higher is on top. */
  z: number;
}

/** Board layout: positions only, keyed by artboard id. */
export interface BoardState {
  positions: Record<string, BoardPosition>;
}

export interface FlowNode {
  id: string;
  /** Node type, for example "brief", "copy" or "image". */
  type: string;
  position: { x: number; y: number };
  data: { [key: string]: JsonValue };
  /** Bumped when the node's output changes. */
  revision?: number;
  /** True when an upstream node changed after this node last ran. */
  stale?: boolean;
  /** The artboard this node renders into, if any. */
  artboardId?: string;
}

export interface FlowEdge {
  id: string;
  source: string;
  target: string;
  sourceHandle?: string;
  targetHandle?: string;
}

export interface FlowState {
  nodes: FlowNode[];
  edges: FlowEdge[];
}

export type AssetKind = "image" | "video" | "audio" | "html" | "font" | "reference" | "other";

/** The rights line every shipped asset carries: inputs, source, licence. */
export interface AssetRights {
  inputs: string[];
  source: string;
  licence: string;
}

export interface Asset {
  id: string;
  kind: AssetKind;
  uri: string;
  rights: AssetRights;
  name?: string;
  mime?: string;
  /** The job that produced this asset, if any. */
  jobId?: string;
  createdAt?: IsoTimestamp;
}

export type JobStatus = "queued" | "running" | "done" | "failed";

export interface Job {
  id: string;
  provider: string;
  status: JobStatus;
  /** The provider's own job id, for example a Higgsfield job id. */
  externalId?: string;
  createdAt: IsoTimestamp;
  updatedAt?: IsoTimestamp;
  /** The artboard, flow node or asset this job works on. */
  targetId?: string;
  /** Credits the job used or reserved. */
  credits?: number;
  error?: string;
}

export interface Version {
  id: string;
  /** The artboard or flow node this version belongs to. */
  targetId: string;
  revision: number;
  createdAt: IsoTimestamp;
  note?: string;
}
