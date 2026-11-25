"""The 24 data tables of SPEC 3.5 and row validation.

Every row carries `id`, `created_at`, `source_url` and `rights_note`. Unknown fields are refused:
put free-form detail in the `data` object that every table has. Corrections append a new row whose
`supersedes` names the old row id. `rehearsal` rows live in data/_rehearsal/ and never count as live.

Types: str, int, float, bool, ts (ISO 8601 string), json (object or array), strs (array of strings).
A field marked `req` must be present and not null. Other fields may be null (null means "unavailable",
never zero).
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Callable


@dataclass(frozen=True)
class Field:
    name: str
    type: str
    req: bool = False
    enum: tuple[str, ...] | None = None
    nonempty: bool = False


def _f(name: str, type_: str, *, req: bool = False, enum: str | None = None, nonempty: bool = False) -> Field:
    return Field(name, type_, req, tuple(enum.split("|")) if enum else None, nonempty or req and type_ == "str")


# Common fields every row has.
COMMON: tuple[Field, ...] = (
    _f("id", "str", req=True),
    _f("created_at", "ts", req=True),
    _f("source_url", "str", req=True),
    _f("rights_note", "str", req=True),
    _f("idempotency_key", "str"),
    _f("supersedes", "str"),
    _f("rehearsal", "bool"),
    _f("data", "json"),
)
COMMON_NAMES = {f.name for f in COMMON}


@dataclass(frozen=True)
class Table:
    name: str
    prefix: str
    fields: tuple[Field, ...]
    internal: bool = False          # source_url / rights_note default to an internal marker
    check: Callable[[dict], list[str]] | None = None
    doc: str = ""
    by_name: dict = field(default_factory=dict, compare=False, repr=False)

    def all_fields(self) -> tuple[Field, ...]:
        return COMMON + self.fields

    def field_map(self) -> dict[str, Field]:
        return {f.name: f for f in self.all_fields()}


def S(name, **kw): return _f(name, "str", **kw)
def I(name, **kw): return _f(name, "int", **kw)
def F(name, **kw): return _f(name, "float", **kw)
def B(name, **kw): return _f(name, "bool", **kw)
def T(name, **kw): return _f(name, "ts", **kw)
def J(name, **kw): return _f(name, "json", **kw)
def L(name, **kw): return _f(name, "strs", **kw)


def _posts_check(row: dict) -> list[str]:
    errs = []
    for k in ("approved_by", "approval_ref"):
        v = row.get(k)
        if not isinstance(v, str) or not v.strip():
            errs.append(f"posts.{k} is required: a post row cannot exist without a person's approval")
    return errs


HEX64 = re.compile(r"^[0-9a-f]{64}$")


def _approvals_check(row: dict) -> list[str]:
    errs = []
    if not HEX64.match(str(row.get("digest", ""))):
        errs.append("approvals.digest must be the full 64-hex SHA-256 digest")
    return errs


_TABLES: list[Table] = [
    Table("creators", "crt", (
        S("platform", req=True, enum="youtube|instagram|tiktok|x|linkedin|other"),
        S("handle", req=True), S("url", req=True), S("niche"), S("why_follow"),
        S("added_by", req=True), S("status", req=True, enum="proposed|active|paused"),
    ), doc="Watchlist. A person picks; the machine may only propose."),
    Table("outliers", "out", (
        S("creator_id", req=True), S("platform", req=True), S("post_url", req=True), T("posted_at"),
        I("views"), I("baseline_views"), F("outlier_score"), F("views_per_day"),
        S("tier", enum="exceptional|notable|none|unavailable"), B("provisional"),
        S("unavailable_reason"), S("topic"), S("hook_text"), S("format"), S("why_it_worked"), T("scanned_at"),
    ), doc="Views over the median of the creator's other uploads (5+ peers, 3+ days old)."),
    Table("hooks", "hok", (
        S("outlier_id"), S("text", req=True),
        S("hook_type", enum="contrarian|question|relatable|stakes|number|past-vs-future|confession|reveal"),
        S("format"), S("pillar_fit"), J("embedding"), S("origin", req=True, enum="outlier|drop-in|ours"),
        F("weight"),
    )),
    Table("signals", "sig", (
        S("source", req=True), S("url"), S("title", req=True), T("seen_at"), S("topic"), F("strength"),
        S("origin_domain"), S("syndicated_of"),
    )),
    Table("trends", "trd", (
        S("topic", req=True), T("first_seen"), I("signal_count"), S("status", req=True, enum="watching|promoted|stale"),
        S("note"), L("origins"),
    )),
    Table("keywords", "kwd", (
        S("term", req=True), S("source", req=True), S("kind", req=True, enum="question|rising|aeo"),
        T("seen_at"), S("pillar"),
    )),
    Table("events", "evt", (
        S("summary", req=True), S("pillar"), S("day"), T("happened_at"), L("evidence_links"),
        S("human_note"), S("actor"), S("privacy", enum="public|internal|sensitive"),
    ), doc="Story-miner rows. Every event has an evidence link or a human note (cut rule 9)."),
    Table("ideas", "ide", (
        S("title", req=True), S("pillar"), S("hook_id"), S("trend_id"), S("event_id"), J("judge_json"),
        S("status", req=True, enum="new|judged|scripted|approved|killed"),
    )),
    Table("scripts", "scr", (
        S("idea_id"), I("version", req=True), S("text", req=True), J("critique_json"), J("rules_gate_json"),
        S("status", req=True, enum="draft|linted|critiqued|approved|recorded|killed"), S("plane_key"),
        I("day"), S("pillar"), L("evidence_refs"), S("ending_type", enum="question|stakes"),
    )),
    Table("specs", "spc", (
        S("script_id"), S("template"), L("blocks"), S("caption_style"), F("length_s"), S("first_frame_type"),
        J("prompt_versions"), J("models"), J("higgsfield"), S("post_id"),
    ), doc="The generation spec joined to every post (SPEC 5 step 1)."),
    Table("assets", "ast", (
        S("path", req=True), S("sha256", req=True), I("bytes"), S("kind"), S("licence", req=True),
        S("scope"), L("job_ids"), B("ai_generated"), S("run_id"),
    ), doc="Index of every asset: id, SHA-256, source, licence, job IDs."),
    Table("renders", "rnd", (
        S("run_id"), S("pipeline"), S("day"), I("version"), S("spec_id"), S("final_path"), S("sha256"),
        S("qc_path"), S("manifest_path"), S("status", enum="rendered|qc_fail|judged|approved|void"),
        T("rendered_at"),
    )),
    Table("judgements", "jdg", (
        S("subject_id", req=True), S("judge", req=True), S("family"), S("modality"), J("scores"),
        F("mean"), B("passed"), B("sealed"), S("blind_pack_sha256"), J("verdict"),
    )),
    Table("approvals", "apr", (
        S("gate", req=True, enum="post|send|spend|claim|rights|name_price|code"),
        S("digest", req=True), S("approver", req=True),
        S("carrier", req=True, enum="slack_thread|plane_comment|mausbot_card"),
        S("decision", req=True, enum="approve|reject|revoke"),
        T("approved_at", req=True), T("expires_at"), T("consumed_at"), S("destination"),
        S("status", enum="active|consumed|expired|revoked|void"), S("target_ref"),
    ), check=_approvals_check, doc="Bound to the full digest of the exact bytes (SPEC 4.2)."),
    Table("posts", "pst", (
        S("script_id"), S("render_id"), S("platform", req=True), S("url"), T("posted_at"),
        S("approved_by"), S("approval_ref"), L("higgsfield_job_ids"), S("poster"), B("ai_label"),
    ), check=_posts_check, doc="approved_by and approval_ref are required."),
    Table("metrics", "met", (
        S("post_id", req=True), T("captured_at", req=True), S("window", enum="24h|48h|7d"),
        I("views"), F("three_sec_hold"), F("avg_watch_s"), I("sends"), I("saves"), I("follows"),
        S("source", req=True), S("timezone"), J("numerators"), J("denominators"),
    ), doc="Null means unavailable. Never write zero for a metric that was not read."),
    Table("experiments", "exp", (
        S("variable", req=True), S("hypothesis"), S("stop_rule", req=True),
        S("status", req=True, enum="proposed|running|stopped|done"), T("started_at"), T("ended_at"),
        J("result"), S("week"),
    )),
    Table("reviews", "rev", (
        S("kind", req=True, enum="monday|fable_goal|other"), S("week", req=True), S("path"),
        J("accepted_changes"), S("decided_by"),
    )),
    Table("aeo_checks", "aeo", (
        S("prompt_id", req=True), S("engine", req=True), T("observed_at", req=True),
        B("mention"), B("denial"), B("link"), I("position"), S("source_surface"), B("owned_citation"),
        S("status", req=True, enum="ok|missing|error"), S("raw_path"),
    ), doc="Mention, denial, link, position and surface are separate fields. A missing engine stays missing."),
    Table("emails", "eml", (
        S("recipient_ref", req=True), S("segment"), S("kind", req=True, enum="warm|cold"), I("step"),
        S("commitment"), S("status", req=True, enum="draft|approved|sent|blocked|suppressed"),
        L("blocked_until"), S("eml_path"),
    ), doc="Reference and keyed commitment only. The real address stays in zs-business."),
    Table("claims", "clm", (
        S("subject_id", req=True), S("claim_text", req=True), S("evidence_ref"), S("surface"),
        S("checked_by"), T("checked_at"), S("status", req=True, enum="open|verified|rejected"),
    )),
    Table("spend", "spn", (
        S("vendor", req=True), S("unit", req=True, enum="usd|credits"), F("amount", req=True),
        S("job_id"), S("model"), S("ticket"), S("purpose"), S("run_id"), S("approved_ref"),
        S("cost_probe"), S("package"),
    ), internal=True, doc="Ledger of metered dollars and Higgsfield credits. `package` is the work package (P01..) a credit spend counts against."),
    Table("runs", "run", (
        S("run_id", req=True), S("pipeline", req=True), S("step", req=True),
        S("event", req=True, enum="start|end|model_call"),
        S("status", req=True, enum="started|ok|failed|skipped"), S("slot_date"), T("started_at"),
        T("finished_at"), F("duration_s"), I("exit_code"), S("log_path"), L("hosts"), L("models"),
        J("env_report"), S("error"),
    ), internal=True, doc="One row per job event. HG4 audits hosts and env_report here."),
    Table("audit", "aud", (
        S("action", req=True), S("actor", req=True), S("subject"), J("detail"),
        S("prev_hash", req=True), S("hash", req=True),
    ), internal=True, doc="Hash chain: each row's hash covers its content and the previous hash."),
]

TABLES: dict[str, Table] = {t.name: t for t in _TABLES}
TABLE_NAMES: tuple[str, ...] = tuple(TABLES)

INTERNAL_SOURCE = "internal:engine"
INTERNAL_RIGHTS = "internal record; no third-party material"


def _is_ts(v: Any) -> bool:
    if not isinstance(v, str):
        return False
    try:
        datetime.fromisoformat(v.replace("Z", "+00:00"))
        return True
    except ValueError:
        return False


def _type_ok(f: Field, v: Any) -> bool:
    t = f.type
    if t == "str":
        return isinstance(v, str)
    if t == "int":
        return isinstance(v, int) and not isinstance(v, bool)
    if t == "float":
        return isinstance(v, (int, float)) and not isinstance(v, bool) and v == v and abs(v) != float("inf")
    if t == "bool":
        return isinstance(v, bool)
    if t == "ts":
        return _is_ts(v)
    if t == "json":
        return isinstance(v, (dict, list))
    if t == "strs":
        return isinstance(v, list) and all(isinstance(x, str) for x in v)
    raise ValueError(f"unknown type {t}")


class ValidationError(ValueError):
    def __init__(self, table: str, errors: list[str]):
        self.table, self.errors = table, errors
        super().__init__(f"{table}: " + "; ".join(errors))


def validate(table: str, row: dict) -> list[str]:
    """Return a list of problems (empty = valid)."""
    t = TABLES.get(table)
    if t is None:
        return [f"unknown table {table!r}"]
    errs: list[str] = []
    fm = t.field_map()
    for k in row:
        if k not in fm:
            errs.append(f"unknown field {k!r} (use the `data` object for free-form detail)")
    for name, f in fm.items():
        v = row.get(name)
        if v is None:
            if f.req:
                errs.append(f"missing required field {name!r}")
            continue
        if not _type_ok(f, v):
            errs.append(f"field {name!r} must be {f.type}, got {type(v).__name__}")
            continue
        if f.enum and v not in f.enum:
            errs.append(f"field {name!r} must be one of {list(f.enum)}, got {v!r}")
        if f.type == "str" and f.nonempty and not v.strip():
            errs.append(f"field {name!r} must not be empty")
    if not errs and t.check:
        errs.extend(t.check(row))
    return errs


def ddl_type(f: Field) -> str:
    return {"str": "TEXT", "int": "INTEGER", "float": "REAL", "bool": "INTEGER", "ts": "TEXT",
            "json": "TEXT", "strs": "TEXT"}[f.type]


def schema_document() -> dict:
    """Machine-readable schema (written to data/schema.json by `engine db schema`)."""
    out = {}
    for t in _TABLES:
        out[t.name] = {
            "prefix": t.prefix, "internal": t.internal, "doc": t.doc,
            "fields": {f.name: {"type": f.type, "required": f.req, **({"enum": list(f.enum)} if f.enum else {})}
                       for f in t.all_fields()},
        }
    return {"schema_version": 1, "tables": out}
