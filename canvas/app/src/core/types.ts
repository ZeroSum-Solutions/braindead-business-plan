/**
 * Shared project types for the canvas app (schema "zs.canvas.project/1").
 *
 * This file is the contract between C1 and the wave 2 slices (ZAB-23, ZAB-24, ZAB-26a).
 * Changes are append-only: add optional fields or new union members; never rename, remove or
 * narrow an existing field. A breaking change needs a new schema string and a migration.
 * One accepted exception (ZAB-177, before any stored project had assets): Asset.uri was narrowed
 * to the schemes in ASSET_URI_SCHEMES (parse.ts).
 */

export const PROJECT_SCHEMA = "zs.canvas.project/1";

/** Plain JSON data, used for open-ended bags such as flow node data. */
export type JsonValue = null | boolean | number | string | JsonValue[] | { [key: string]: JsonValue };

/** A plain JSON object. */
export type JsonObject = { [key: string]: JsonValue };

/**
 * Open-ended data a slice stores on a record without a core field of its own. Every key is
 * `<namespace>:<name>` (see META_KEY_PATTERN in parse.ts), one namespace per slice, for example
 * `refs:pinnedAt`. Values are plain JSON. A slice reads and writes only its own namespace.
 */
export type Meta = JsonObject;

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
  /** Flow (dependency) graph. Empty in C1; ZAB-24 fills it. */
  flow: FlowState;
  assets: Asset[];
  jobs: Job[];
  versions: Version[];
  /** The brand kit this project uses: a reference into zs-business only, never the kit's tokens. */
  brandKitRef?: BrandKitRef;
  meta?: Meta;
}

/**
 * A reference to a brand kit held elsewhere (zs-business). Tokens are resolved at render time and
 * never stored in the project: client brand data stays in zs-business.
 */
export interface BrandKitRef {
  /** Where the kit lives, for example "zs-business". */
  source: string;
  /** The kit's id in that source. */
  id: string;
  /** The kit version the project was built against, if the source versions kits. */
  version?: string;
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
  /** The size preset this artboard was made from (ZAB-26a), if any. */
  presetId?: string;
  meta?: Meta;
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
  /**
   * The revision of each input node (key: a node id in the same flow) when this node last ran.
   * A node is stale when an input's current revision differs, so staleness survives a reload.
   */
  inputRevisions?: Record<string, number>;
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
  /** The flow view's last pan and zoom. */
  viewport?: FlowViewport;
}

export interface FlowViewport {
  x: number;
  y: number;
  /** Greater than 0. */
  zoom: number;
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
  /** Where the asset is. The scheme must be one of ASSET_URI_SCHEMES (parse.ts). */
  uri: string;
  rights: AssetRights;
  name?: string;
  mime?: string;
  /** The job that produced this asset, if any. */
  jobId?: string;
  createdAt?: IsoTimestamp;
  /** The service the asset came from, for example "savee" or "rebrand" for a reference. */
  provider?: string;
  /** The asset's id in that service. */
  externalId?: string;
  /** An https: image to hot-link as a preview. A link only: its bytes are never stored. */
  previewUrl?: string;
  /** For an export: the artboard (or flow node) it was made from. Not checked, so it can outlive it. */
  targetId?: string;
  /** For an export: the revision of `targetId` it was made from. */
  revision?: number;
  meta?: Meta;
}

export type JobStatus = "queued" | "running" | "done" | "failed" | "cancelled";

export interface Job {
  id: string;
  provider: string;
  status: JobStatus;
  /** The provider's own job id, for example a Higgsfield job id. */
  externalId?: string;
  /** The media runtime's task id (Mish), apart from the provider's job id. */
  runtimeId?: string;
  /** The model the job ran, for example a provider model name. */
  model?: string;
  createdAt: IsoTimestamp;
  updatedAt?: IsoTimestamp;
  /** The artboard, flow node or asset this job works on. */
  targetId?: string;
  /** Credits the job used or reserved. */
  credits?: number;
  error?: string;
  meta?: Meta;
}

export interface Version {
  id: string;
  /** The artboard or flow node this version belongs to. */
  targetId: string;
  revision: number;
  createdAt: IsoTimestamp;
  note?: string;
  /**
   * The artboard's content and size at this revision. An approved artboard version carries it,
   * so later edits never change what was approved.
   */
  content?: VersionContent;
  /** When a person approved this version. Set together with `approvedBy`. */
  approvedAt?: IsoTimestamp;
  /** The person who approved it. Set together with `approvedAt`. */
  approvedBy?: string;
  meta?: Meta;
}

export interface VersionContent {
  html: string;
  width: number;
  height: number;
}
