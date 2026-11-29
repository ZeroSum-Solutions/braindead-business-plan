import {
  PROJECT_SCHEMA,
  type Artboard,
  type ArtboardKind,
  type Asset,
  type AssetKind,
  type BoardPosition,
  type BoardState,
  type BrandKitRef,
  type FlowEdge,
  type FlowNode,
  type FlowState,
  type FlowViewport,
  type Job,
  type JobStatus,
  type JsonValue,
  type Meta,
  type Project,
  type Version,
  type VersionContent,
} from "./types.ts";

/**
 * Validation at the boundary. `parseProject` accepts anything (JSON from storage, a file, another
 * slice's update) and returns a fresh, valid Project or throws a ProjectParseError that names the
 * bad field. Unknown keys are dropped; optional keys are copied only when present, so a valid
 * project survives a save/load round trip deep-equal.
 */
export class ProjectParseError extends Error {
  readonly path: string;

  constructor(path: string, message: string) {
    super(`${path}: ${message}`);
    this.name = "ProjectParseError";
    this.path = path;
  }
}

/** Ids: 1-128 characters, letters, digits, ".", "_" or "-", starting with a letter or digit. */
export const ID_PATTERN = /^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$/;
const ISO_UTC = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,3})?Z$/;
/** Largest artboard side in CSS pixels. */
export const MAX_ARTBOARD_SIDE = 16384;
const MAX_JSON_DEPTH = 64;

const ARTBOARD_KINDS: readonly ArtboardKind[] = ["web", "ad", "social", "storyboard"];
const ASSET_KINDS: readonly AssetKind[] = ["image", "video", "audio", "html", "font", "reference", "other"];
const JOB_STATUSES: readonly JobStatus[] = ["queued", "running", "done", "failed", "cancelled"];

/**
 * URI schemes an Asset.uri may use. Anything else (http:, blob:, javascript:, file:, a bare path)
 * is rejected, so a consumer never has to guess what a stored uri can be.
 * - `https:` a link, for example a reference page;
 * - `data:` bytes inline (keep them small: the browser store holds a few MB);
 * - `mish:<projectId>/<relPath>` a Mish media output, with no host; the server resolves it to bytes.
 * `asset:` is for artboard HTML only, and a stored `blob:` URL is dead after a reload.
 */
export const ASSET_URI_SCHEMES = ["https:", "data:", "mish:"] as const;
export type AssetUriScheme = (typeof ASSET_URI_SCHEMES)[number];

/** Meta keys: `<namespace>:<name>`, one lower-case namespace per slice, for example `refs:pinnedAt`. */
export const META_KEY_PATTERN = /^[a-z][a-z0-9-]{0,31}:[A-Za-z0-9._-]{1,128}$/;

type Obj = Record<string, unknown>;

function fail(path: string, message: string): never {
  throw new ProjectParseError(path, message);
}

function describe(value: unknown): string {
  if (value === undefined) return "undefined";
  if (value === null) return "null";
  if (Array.isArray(value)) return "an array";
  if (typeof value === "string") return JSON.stringify(value.length > 40 ? `${value.slice(0, 40)}…` : value);
  return typeof value === "object" ? "an object" : String(value);
}

function obj(value: unknown, path: string): Obj {
  if (typeof value !== "object" || value === null || Array.isArray(value)) {
    fail(path, `must be an object (got ${describe(value)})`);
  }
  return value as Obj;
}

function arr(value: unknown, path: string): unknown[] {
  if (!Array.isArray(value)) fail(path, `must be an array (got ${describe(value)})`);
  return value;
}

function str(value: unknown, path: string): string {
  if (typeof value !== "string") fail(path, `must be a string (got ${describe(value)})`);
  return value;
}

function nonEmpty(value: unknown, path: string): string {
  const s = str(value, path);
  if (s.trim() === "") fail(path, "must not be empty");
  return s;
}

function id(value: unknown, path: string): string {
  const s = str(value, path);
  if (!ID_PATTERN.test(s)) fail(path, `is not a valid id (got ${describe(s)})`);
  return s;
}

function timestamp(value: unknown, path: string): string {
  const s = str(value, path);
  if (!ISO_UTC.test(s) || !Number.isFinite(Date.parse(s))) {
    fail(path, `must be an ISO 8601 UTC timestamp (got ${describe(s)})`);
  }
  return s;
}

function finite(value: unknown, path: string): number {
  if (typeof value !== "number" || !Number.isFinite(value)) fail(path, `must be a finite number (got ${describe(value)})`);
  return value;
}

function positive(value: unknown, path: string): number {
  const n = finite(value, path);
  if (n <= 0) fail(path, `must be greater than 0 (got ${n})`);
  return n;
}

function int(value: unknown, path: string, min: number, max = Number.MAX_SAFE_INTEGER): number {
  const n = finite(value, path);
  if (!Number.isInteger(n) || n < min || n > max) fail(path, `must be an integer from ${min} to ${max} (got ${n})`);
  return n;
}

function bool(value: unknown, path: string): boolean {
  if (typeof value !== "boolean") fail(path, `must be true or false (got ${describe(value)})`);
  return value;
}

function oneOf<T extends string>(value: unknown, path: string, options: readonly T[]): T {
  if (typeof value !== "string" || !(options as readonly string[]).includes(value)) {
    fail(path, `must be one of ${options.join(", ")} (got ${describe(value)})`);
  }
  return value as T;
}

/** Copies `source[key]` through `parse` into `target` when the key is present and not undefined. */
function opt<T, K extends keyof T>(
  target: T,
  key: K,
  source: Obj,
  path: string,
  parse: (value: unknown, path: string) => T[K],
): void {
  const value = source[key as string];
  if (value !== undefined) target[key] = parse(value, `${path}.${String(key)}`);
}

function json(value: unknown, path: string, depth = 0): JsonValue {
  if (depth > MAX_JSON_DEPTH) fail(path, `nests deeper than ${MAX_JSON_DEPTH} levels`);
  if (value === null || typeof value === "string" || typeof value === "boolean") return value;
  if (typeof value === "number") return finite(value, path);
  if (Array.isArray(value)) return value.map((item, i) => json(item, `${path}[${i}]`, depth + 1));
  return jsonObject(value, path, depth);
}

function jsonObject(value: unknown, path: string, depth = 0): { [key: string]: JsonValue } {
  const source = obj(value, path);
  const proto = Object.getPrototypeOf(source) as unknown;
  if (proto !== Object.prototype && proto !== null) fail(path, "must be a plain JSON object");
  const out: { [key: string]: JsonValue } = {};
  for (const [key, item] of Object.entries(source)) {
    if (key === "__proto__") fail(`${path}.${key}`, "is not an allowed key");
    if (item !== undefined) out[key] = json(item, `${path}.${key}`, depth + 1);
  }
  return out;
}

/** Meta: a JSON object whose top-level keys follow META_KEY_PATTERN. */
function meta(value: unknown, path: string): Meta {
  const out = jsonObject(value, path);
  for (const key of Object.keys(out)) {
    if (!META_KEY_PATTERN.test(key)) fail(`${path}.${key}`, "is not a <namespace>:<name> meta key");
  }
  return out;
}

/** A link to an https: resource on a named host. */
function httpsUrl(value: unknown, path: string): string {
  const s = nonEmpty(value, path);
  let url: URL;
  try {
    url = new URL(s);
  } catch {
    fail(path, `is not a URL (got ${describe(s)})`);
  }
  if (url.protocol !== "https:" || url.hostname === "" || s !== s.trim()) fail(path, `must be an https: URL (got ${describe(s)})`);
  return s;
}

/**
 * A Mish output reference: `mish:<projectId>/<relPath>`. The project id follows Mish's own rule
 * (`isSafeId`: 1-128 of `A-Za-z0-9._-`, not only dots). relPath is one or more segments with no
 * `.` or `..`, no empty part, no backslash, `%`, `?`, `#`, whitespace or control character. Mish
 * output names (`sanitizeName`: Unicode letters, digits, `._-`) always pass.
 */
const MISH_PROJECT_ID = /^(?!\.+$)[A-Za-z0-9._-]{1,128}$/;
const MISH_SEGMENT = /^[^\u0000-\u0020\u007f/\\?#%]+$/;

export function isMishUri(value: string): boolean {
  if (!value.startsWith("mish:")) return false;
  const [projectId, ...segments] = value.slice("mish:".length).split("/");
  return (
    projectId !== undefined &&
    MISH_PROJECT_ID.test(projectId) &&
    segments.length > 0 &&
    segments.every((segment) => segment !== "." && segment !== ".." && MISH_SEGMENT.test(segment))
  );
}

/** An Asset.uri: non-empty, with a scheme from ASSET_URI_SCHEMES and a well-formed body. */
function assetUri(value: unknown, path: string): string {
  const s = nonEmpty(value, path);
  const colon = s.indexOf(":");
  const scheme = colon > 0 ? s.slice(0, colon + 1).toLowerCase() : "";
  if (!(ASSET_URI_SCHEMES as readonly string[]).includes(scheme)) {
    fail(path, `must use one of ${ASSET_URI_SCHEMES.join(", ")} (got ${describe(s)})`);
  }
  if (scheme === "https:") return httpsUrl(s, path);
  const wellFormed = scheme === "data:" ? s === s.trim() && /^data:[^,]*,/i.test(s) : isMishUri(s);
  if (!wellFormed) fail(path, `is not a well-formed ${scheme} URI (got ${describe(s)})`);
  return s;
}

function uniqueIds(items: readonly { id: string }[], path: string): Set<string> {
  const seen = new Set<string>();
  items.forEach((item, i) => {
    if (seen.has(item.id)) fail(`${path}[${i}].id`, `duplicates id ${describe(item.id)}`);
    seen.add(item.id);
  });
  return seen;
}

function parseArtboard(value: unknown, path: string): Artboard {
  const o = obj(value, path);
  const content = obj(o.content, `${path}.content`);
  const artboard: Artboard = {
    id: id(o.id, `${path}.id`),
    name: nonEmpty(o.name, `${path}.name`),
    kind: oneOf(o.kind, `${path}.kind`, ARTBOARD_KINDS),
    width: int(o.width, `${path}.width`, 1, MAX_ARTBOARD_SIDE),
    height: int(o.height, `${path}.height`, 1, MAX_ARTBOARD_SIDE),
    content: { html: str(content.html, `${path}.content.html`) },
    revision: int(o.revision, `${path}.revision`, 0),
  };
  opt(artboard, "assetIds", o, path, (v, p) => arr(v, p).map((item, i) => id(item, `${p}[${i}]`)));
  opt(artboard, "presetId", o, path, id);
  opt(artboard, "meta", o, path, meta);
  return artboard;
}

function parsePosition(value: unknown, path: string): BoardPosition {
  const o = obj(value, path);
  return {
    x: finite(o.x, `${path}.x`),
    y: finite(o.y, `${path}.y`),
    w: positive(o.w, `${path}.w`),
    h: positive(o.h, `${path}.h`),
    z: finite(o.z, `${path}.z`),
  };
}

function parseBoard(value: unknown, path: string, artboardIds: ReadonlySet<string>): BoardState {
  const o = obj(value, path);
  const positions = obj(o.positions, `${path}.positions`);
  const out: Record<string, BoardPosition> = {};
  for (const [key, position] of Object.entries(positions)) {
    if (!artboardIds.has(key)) fail(`${path}.positions.${key}`, "names no artboard in this project");
    out[key] = parsePosition(position, `${path}.positions.${key}`);
  }
  return { positions: out };
}

function parseFlowNode(value: unknown, path: string, artboardIds: ReadonlySet<string>): FlowNode {
  const o = obj(value, path);
  const position = obj(o.position, `${path}.position`);
  const node: FlowNode = {
    id: id(o.id, `${path}.id`),
    type: nonEmpty(o.type, `${path}.type`),
    position: { x: finite(position.x, `${path}.position.x`), y: finite(position.y, `${path}.position.y`) },
    data: jsonObject(o.data, `${path}.data`),
  };
  opt(node, "revision", o, path, (v, p) => int(v, p, 0));
  opt(node, "stale", o, path, bool);
  opt(node, "artboardId", o, path, (v, p) => {
    const artboardId = id(v, p);
    if (!artboardIds.has(artboardId)) fail(p, "names no artboard in this project");
    return artboardId;
  });
  opt(node, "inputRevisions", o, path, (v, p) => {
    const out: Record<string, number> = {};
    for (const [key, revision] of Object.entries(obj(v, p))) out[id(key, `${p} key`)] = int(revision, `${p}.${key}`, 0);
    return out;
  });
  return node;
}

function parseFlowEdge(value: unknown, path: string, nodeIds: ReadonlySet<string>): FlowEdge {
  const o = obj(value, path);
  const edge: FlowEdge = { id: id(o.id, `${path}.id`), source: id(o.source, `${path}.source`), target: id(o.target, `${path}.target`) };
  if (!nodeIds.has(edge.source)) fail(`${path}.source`, "names no flow node");
  if (!nodeIds.has(edge.target)) fail(`${path}.target`, "names no flow node");
  opt(edge, "sourceHandle", o, path, str);
  opt(edge, "targetHandle", o, path, str);
  return edge;
}

function parseFlow(value: unknown, path: string, artboardIds: ReadonlySet<string>): FlowState {
  const o = obj(value, path);
  const nodes = arr(o.nodes, `${path}.nodes`).map((v, i) => parseFlowNode(v, `${path}.nodes[${i}]`, artboardIds));
  const nodeIds = uniqueIds(nodes, `${path}.nodes`);
  const edges = arr(o.edges, `${path}.edges`).map((v, i) => parseFlowEdge(v, `${path}.edges[${i}]`, nodeIds));
  uniqueIds(edges, `${path}.edges`);
  nodes.forEach((node, i) => {
    for (const inputId of Object.keys(node.inputRevisions ?? {})) {
      if (!nodeIds.has(inputId)) fail(`${path}.nodes[${i}].inputRevisions.${inputId}`, "names no flow node");
    }
  });
  const flow: FlowState = { nodes, edges };
  opt(flow, "viewport", o, path, parseViewport);
  return flow;
}

function parseViewport(value: unknown, path: string): FlowViewport {
  const o = obj(value, path);
  return { x: finite(o.x, `${path}.x`), y: finite(o.y, `${path}.y`), zoom: positive(o.zoom, `${path}.zoom`) };
}

function parseAsset(value: unknown, path: string): Asset {
  const o = obj(value, path);
  const rights = obj(o.rights, `${path}.rights`);
  const asset: Asset = {
    id: id(o.id, `${path}.id`),
    kind: oneOf(o.kind, `${path}.kind`, ASSET_KINDS),
    uri: assetUri(o.uri, `${path}.uri`),
    rights: {
      inputs: arr(rights.inputs, `${path}.rights.inputs`).map((v, i) => nonEmpty(v, `${path}.rights.inputs[${i}]`)),
      source: nonEmpty(rights.source, `${path}.rights.source`),
      licence: nonEmpty(rights.licence, `${path}.rights.licence`),
    },
  };
  opt(asset, "name", o, path, str);
  opt(asset, "mime", o, path, nonEmpty);
  opt(asset, "jobId", o, path, id);
  opt(asset, "createdAt", o, path, timestamp);
  opt(asset, "provider", o, path, nonEmpty);
  opt(asset, "externalId", o, path, nonEmpty);
  opt(asset, "previewUrl", o, path, httpsUrl);
  opt(asset, "targetId", o, path, id);
  opt(asset, "revision", o, path, (v, p) => int(v, p, 0));
  opt(asset, "meta", o, path, meta);
  return asset;
}

function parseJob(value: unknown, path: string): Job {
  const o = obj(value, path);
  const job: Job = {
    id: id(o.id, `${path}.id`),
    provider: nonEmpty(o.provider, `${path}.provider`),
    status: oneOf(o.status, `${path}.status`, JOB_STATUSES),
    createdAt: timestamp(o.createdAt, `${path}.createdAt`),
  };
  opt(job, "externalId", o, path, nonEmpty);
  opt(job, "runtimeId", o, path, nonEmpty);
  opt(job, "model", o, path, nonEmpty);
  opt(job, "updatedAt", o, path, timestamp);
  opt(job, "targetId", o, path, id);
  opt(job, "credits", o, path, (v, p) => {
    const n = finite(v, p);
    if (n < 0) fail(p, `must not be negative (got ${n})`);
    return n;
  });
  opt(job, "error", o, path, str);
  opt(job, "meta", o, path, meta);
  return job;
}

function parseVersion(value: unknown, path: string): Version {
  const o = obj(value, path);
  const version: Version = {
    id: id(o.id, `${path}.id`),
    targetId: id(o.targetId, `${path}.targetId`),
    revision: int(o.revision, `${path}.revision`, 0),
    createdAt: timestamp(o.createdAt, `${path}.createdAt`),
  };
  opt(version, "note", o, path, str);
  opt(version, "content", o, path, parseVersionContent);
  opt(version, "approvedAt", o, path, timestamp);
  opt(version, "approvedBy", o, path, nonEmpty);
  if ((version.approvedAt === undefined) !== (version.approvedBy === undefined)) {
    fail(`${path}.${version.approvedAt === undefined ? "approvedAt" : "approvedBy"}`, "must be set together with approvedAt and approvedBy");
  }
  opt(version, "meta", o, path, meta);
  return version;
}

function parseVersionContent(value: unknown, path: string): VersionContent {
  const o = obj(value, path);
  return {
    html: str(o.html, `${path}.html`),
    width: int(o.width, `${path}.width`, 1, MAX_ARTBOARD_SIDE),
    height: int(o.height, `${path}.height`, 1, MAX_ARTBOARD_SIDE),
  };
}

function parseBrandKitRef(value: unknown, path: string): BrandKitRef {
  const o = obj(value, path);
  const ref: BrandKitRef = { source: nonEmpty(o.source, `${path}.source`), id: nonEmpty(o.id, `${path}.id`) };
  opt(ref, "version", o, path, nonEmpty);
  return ref;
}

/** Validates `input` as a schema "zs.canvas.project/1" project and returns a fresh copy. */
export function parseProject(input: unknown): Project {
  const o = obj(input, "project");
  if (o.schema !== PROJECT_SCHEMA) {
    fail("project.schema", `must be ${JSON.stringify(PROJECT_SCHEMA)} (got ${describe(o.schema)})`);
  }

  const artboards = arr(o.artboards, "project.artboards").map((v, i) => parseArtboard(v, `project.artboards[${i}]`));
  const artboardIds = uniqueIds(artboards, "project.artboards");
  const assets = arr(o.assets, "project.assets").map((v, i) => parseAsset(v, `project.assets[${i}]`));
  const assetIds = uniqueIds(assets, "project.assets");
  const jobs = arr(o.jobs, "project.jobs").map((v, i) => parseJob(v, `project.jobs[${i}]`));
  const jobIds = uniqueIds(jobs, "project.jobs");
  const versions = arr(o.versions, "project.versions").map((v, i) => parseVersion(v, `project.versions[${i}]`));
  uniqueIds(versions, "project.versions");

  artboards.forEach((artboard, i) => {
    artboard.assetIds?.forEach((assetId, j) => {
      if (!assetIds.has(assetId)) fail(`project.artboards[${i}].assetIds[${j}]`, "names no asset in this project");
    });
  });
  assets.forEach((asset, i) => {
    if (asset.jobId !== undefined && !jobIds.has(asset.jobId)) fail(`project.assets[${i}].jobId`, "names no job in this project");
  });

  const project: Project = {
    schema: PROJECT_SCHEMA,
    id: id(o.id, "project.id"),
    name: nonEmpty(o.name, "project.name"),
    createdAt: timestamp(o.createdAt, "project.createdAt"),
    updatedAt: timestamp(o.updatedAt, "project.updatedAt"),
    artboards,
    board: parseBoard(o.board, "project.board", artboardIds),
    flow: parseFlow(o.flow, "project.flow", artboardIds),
    assets,
    jobs,
    versions,
  };
  opt(project, "brandKitRef", o, "project", parseBrandKitRef);
  opt(project, "meta", o, "project", meta);
  return project;
}
