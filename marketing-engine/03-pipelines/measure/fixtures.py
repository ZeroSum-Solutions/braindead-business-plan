"""Fixture and synthetic rows can never count as live (ZAB-68, audit item 7).

The rehearsal replay keeps its rows in `data/_rehearsal/`, and the store refuses a rehearsal row in a live file. This module
is the second wall: a row that sits in a LIVE table but still carries a fixture mark (a hand-edited file, a copied row, a test
fixture written to the wrong store) is detected by its content and left out of every live total, every live join and every
live reading. One list of marks drives both the Python test and the SQL text the dashboard uses, so the two cannot drift
(a test runs the SQL on SQLite and compares it with the Python answer).

A mark is anything that says "this post was never published by us":
  * `approved_by` is the rehearsal label, `approval_ref` starts with `rehearsal:`, `poster` is the fixture poster;
  * `source_url` starts with `internal:rehearsal` (the rehearsal source on every replay row);
  * `url` is a `rehearsal://` URL or sits on an example or loopback host;
  * `data.label` is the rehearsal label, or `data.synthetic` is true;
  * a metric row whose confirmation mode is `fixture`, or whose post is one of the above.
"""
from __future__ import annotations

from _lib.data import Store

LABEL = "internal_rehearsal"
FIXTURE_POSTER = "rehearsal-fixture"
APPROVAL_PREFIX = "rehearsal:"
SOURCE_PREFIX = "internal:rehearsal"
#: lower-case URL fragments that name a placeholder, never a real public post (no scheme written out: dashboard.json carries
#: this text and the page must hold no URL)
URL_MARKS: tuple[str, ...] = ("rehearsal:", "//example.", "//localhost", "//127.0.0.1", "file:")


def _s(v) -> str:
    return v if isinstance(v, str) else ""


def post_fixture_reason(row: dict) -> str | None:
    """Why a posts row is a fixture, or None when it carries no mark."""
    d = row.get("data") if isinstance(row.get("data"), dict) else {}
    if row.get("rehearsal") is True:
        return "the row is flagged rehearsal"
    if _s(row.get("approved_by")) == LABEL:
        return f"approved_by is {LABEL!r}"
    if _s(row.get("approval_ref")).startswith(APPROVAL_PREFIX):
        return f"approval_ref starts with {APPROVAL_PREFIX!r}"
    if _s(row.get("poster")) == FIXTURE_POSTER:
        return f"poster is {FIXTURE_POSTER!r}"
    if _s(row.get("source_url")).startswith(SOURCE_PREFIX):
        return f"source_url starts with {SOURCE_PREFIX!r}"
    url = _s(row.get("url")).strip().lower()
    if any((url.startswith(m) if m.endswith(":") else m in url) for m in URL_MARKS):
        return f"url {row.get('url')!r} is a placeholder, not a public post"
    if d.get("label") == LABEL:
        return f"data.label is {LABEL!r}"
    if d.get("synthetic") is True:
        return "data.synthetic is true"
    return None


def metric_fixture_reason(row: dict, fixture_post_ids: set[str] | frozenset[str] = frozenset()) -> str | None:
    d = row.get("data") if isinstance(row.get("data"), dict) else {}
    conf = d.get("confirmation") if isinstance(d.get("confirmation"), dict) else {}
    if row.get("rehearsal") is True:
        return "the row is flagged rehearsal"
    if _s(row.get("source_url")).startswith(SOURCE_PREFIX):
        return f"source_url starts with {SOURCE_PREFIX!r}"
    if conf.get("mode") == "fixture":
        return "the screenshot confirmation mode is 'fixture'"
    if row.get("post_id") in fixture_post_ids:
        return "the post it belongs to is a fixture"
    return None


def fixture_post_ids(store: Store) -> set[str]:
    """Ids of every live-table post row (any version) that carries a fixture mark."""
    return {p["id"] for p in store.read("posts", rehearsal=False) if post_fixture_reason(p)}


def live_posts(store: Store) -> list[dict]:
    """Current live posts without the fixture-marked ones. The only list a live total may count."""
    return [p for p in store.current("posts", rehearsal=False) if not post_fixture_reason(p)]


def live_metrics(store: Store) -> list[dict]:
    bad = fixture_post_ids(store)
    return [m for m in store.current("metrics", rehearsal=False) if not metric_fixture_reason(m, bad)]


def excluded(store: Store) -> dict:
    """What the live totals left out, with the reason for each, so the exclusion is visible and never silent."""
    posts = [{"id": p["id"], "reason": post_fixture_reason(p)} for p in store.current("posts", rehearsal=False)
             if post_fixture_reason(p)]
    bad = fixture_post_ids(store)
    mets = [{"id": m["id"], "reason": metric_fixture_reason(m, bad)} for m in store.current("metrics", rehearsal=False)
            if metric_fixture_reason(m, bad)]
    return {"posts": posts, "metrics": mets}


# ---- the same rules as SQL, for dashboard.json (every figure carries its SQL) ----------------------------
def sql_post_is_fixture(alias: str = "") -> str:
    a = f"{alias}." if alias else ""
    parts = [f"COALESCE({a}rehearsal,0)=1", f"COALESCE({a}approved_by,'')='{LABEL}'",
             f"COALESCE({a}approval_ref,'') LIKE '{APPROVAL_PREFIX}%'", f"COALESCE({a}poster,'')='{FIXTURE_POSTER}'",
             f"COALESCE({a}source_url,'') LIKE '{SOURCE_PREFIX}%'"]
    parts += [(f"LOWER(COALESCE({a}url,'')) LIKE '{m}%'" if m.endswith(":") else f"instr(LOWER(COALESCE({a}url,'')), '{m}') > 0")
              for m in URL_MARKS]
    parts += [f"COALESCE(json_extract({a}data,'$.label'),'')='{LABEL}'", f"COALESCE(json_extract({a}data,'$.synthetic'),0) IN (1,'true')"]
    return "(" + " OR ".join(parts) + ")"


def sql_metric_is_fixture(alias: str = "") -> str:
    a = f"{alias}." if alias else ""
    return ("(" + " OR ".join([f"COALESCE({a}rehearsal,0)=1", f"COALESCE({a}source_url,'') LIKE '{SOURCE_PREFIX}%'",
                               f"COALESCE(json_extract({a}data,'$.confirmation.mode'),'')='fixture'",
                               f"{a}post_id IN (SELECT id FROM posts WHERE rehearsal=0 AND {sql_post_is_fixture()})"]) + ")")
