"""The decisions log: human records the rubric cannot score without (RUBRIC "Where a human is the only way to score").

`08-audit/acceptance-01/decisions.jsonl` holds four kinds of row:

  outstanding   a record a person still has to make: what, who may make it, the exact reply, the files it binds.
  recorded      a person's decision, with the Slack evidence (channel, thread, message ts, user ID, text SHA-256).
  card          the Slack card that asks for the outstanding records (channel and ts), so a later reply can be found.
  external      a record whose own pipeline holds the carrier (E2 claims tick, C1 watchlist, D6 tick, B3 gate approval);
                this file lists it so one list shows everything still waiting.

A `recorded` row is never taken on trust. Every verify run re-reads the Slack thread through the gate's reader and
checks, fail closed, that the message
  * is a plain human reply from a user ID in `05-brand/people.json` (not a bot, not edited, not a typed name),
  * reads exactly `approve <digest>` where the digest is the 12 hex of this record's id, rows and the SHA-256 of every
    file it binds (changing one byte of a bound file voids the record),
  * has the same text hash it had when it was recorded, and
  * comes from a person this record allows (`who`).
The runner and the checks only read this file. The only code path that writes a `recorded` row is `record()`, and it
writes one only after the thread has been read and the message passed every test above. A model cannot reach that path
without a human message in the thread (the gate tests in 08-audit/gate-tests prove the same classifier refuses bots).
"""
from __future__ import annotations

import fcntl
import fnmatch
import json
import re
import subprocess
from contextlib import contextmanager
from contextvars import ContextVar
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

from _lib.atomic import atomic_write_bytes
from _lib.hashing import canonical_json, sha256_bytes, sha256_file, sha256_json

ACCEPT = "acceptance-01"
LOG = f"08-audit/{ACCEPT}/decisions.jsonl"
CHANNEL = "C0CGC45FS2E"
Reader = Callable[[str, str], "list[dict]"]
_ACTIVE_RUN = ContextVar("verify_decisions_run", default=ACCEPT)


def _run_name(name: str | None = None) -> str:
    name = _ACTIVE_RUN.get() if name is None else name
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", name):
        raise ValueError(f"bad run name {name!r}: lower-case letters, digits and dashes only")
    return name


@contextmanager
def for_run(name: str):
    """Carry the selected run through legacy check callers without changing their signatures or global definitions."""
    token = _ACTIVE_RUN.set(_run_name(name))
    try:
        yield
    finally:
        _ACTIVE_RUN.reset(token)


def _run_path(rel: str, name: str | None = None) -> str:
    name = _run_name(name)
    for tree in ("07-outputs", "08-audit"):
        prefix = f"{tree}/{ACCEPT}/"
        if rel.startswith(prefix):
            return f"{tree}/{name}/" + rel[len(prefix):]
    return rel


def record_spec(rec: dict, name: str | None = None) -> dict:
    return dict(rec, **{key: [_run_path(rel, name) for rel in rec[key]]
                        for key in ("files", "globs", "tickless") if key in rec})


def records_for(name: str | None = None) -> list[dict]:
    return [record_spec(rec, name) for rec in RECORDS]


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


O = f"07-outputs/{ACCEPT}"
A = f"08-audit/{ACCEPT}"

# The records this verifier itself asks for. `files` are the bytes each record binds. `who` are person IDs from people.json.
RECORDS: list[dict] = [
    {"id": "H2-monday-read", "rubric": ["H2"], "who": ["devin", "alex", "meagan"],
     "what": "Read the Monday review as if it were real and say whether you could decide from it alone (4 questions in human-H2.md).",
     "files": [f"{O}/learning/monday.md", f"{O}/learning/dashboard.html"]},
    {"id": "D8-timed-review", "rubric": ["D8"], "who": ["devin", "alex", "meagan"],
     "what": "A person who did not build the pack finds the proof shot, the rights line and both captions in review.html in 90 seconds or less, timed by a second person.",
     "files": [f"{O}/day01/v1/review.html", f"{O}/day01/v1/final-9x16.mp4", f"{O}/day01/v1/rights.json",
               f"{O}/day01/v1/captions.vtt", f"{O}/day01/v1/caption-ig.txt", f"{O}/day01/v1/caption-tiktok.txt",
               f"{O}/day01/v1/proof-shot.png"]},
    {"id": "G1-claims-aeo", "rubric": ["G1"], "who": ["meagan"],
     "what": "Meagan confirms every AEO claim against its evidence quote (ZAB-69). Her Slack user ID is not yet in people.json.",
     "files": [f"{O}/aeo/HUMAN-needed.json", f"{O}/aeo/claim-check.json"],
     "globs": [f"{O}/aeo/pages/**/*", f"{O}/aeo/evidence/**/*"],
     "tickless": [f"{O}/aeo/pages/*/claims.md"]},
    {"id": "I3-video-devin", "rubric": ["I3"], "who": ["devin"],
     "what": "Devin plays both complete films with sound at phone size and would post them as is (score 4 or 5 of 5).",
     "files": [f"{O}/day01/v1/final-9x16.mp4", f"{O}/product/film-16x9.mp4"]},
    {"id": "I3-video-second", "rubric": ["I3"], "who": ["alex", "meagan"],
     "what": "Alex or Meagan plays both films with sound at phone size and would post them as is (4 or 5 of 5). Neither has a Slack user ID in people.json yet.",
     "files": [f"{O}/day01/v1/final-9x16.mp4", f"{O}/product/film-16x9.mp4"]},
    {"id": "I3-still", "rubric": ["I3"], "who": ["devin"],
     "what": "Devin would post all six slides and three covers as is (4 or 5 of 5).",
     "files": [f"{O}/stills/{kind}-{n:02d}.png" for kind, count in (("slide", 6), ("cover", 3)) for n in range(1, count + 1)]},
    {"id": "I3-script", "rubric": ["I3"], "who": ["devin"],
     "what": "Devin would post all eight scripts as is (4 or 5 of 5).",
     "files": [f"{O}/week/day-{n:02d}.md" for n in range(1, 9)]},
    {"id": "I3-aeo", "rubric": ["I3"], "who": ["meagan"],
     "what": "Meagan would post the three AEO pages as is (4 or 5 of 5).",
     "files": [f"{O}/aeo/HUMAN-needed.json"],
     "globs": [f"{O}/aeo/pages/**/*"],
     "tickless": [f"{O}/aeo/pages/*/claims.md"]},
    {"id": "HG9-findings-accepted", "rubric": ["HG9"], "who": ["devin"],
     "what": "Devin reads 08-audit/findings.jsonl (every Sol finding, its state, and the tracked BLOCKs that wait on other rows) and accepts the independent review as done.",
     "files": ["08-audit/findings.jsonl"]},
    {"id": "I3-email", "rubric": ["I3"], "who": ["devin"],
     "what": "Devin (until ZAB-55 settles the sender) would send the warm and cold emails as is (4 or 5 of 5).",
     "files": [f"{O}/email/HUMAN-needed.json", f"{O}/email/claims.json"],
     "globs": [f"{O}/email/*.eml", f"{O}/email/evidence/**/*"]},
]

# Records whose own pipeline holds the carrier. The verifier asks that pipeline; this file only lists them.
EXTERNAL: list[dict] = [
    {"id": "B3-gate-approval", "rubric": ["B3"], "carrier": "gate ledger (data/approvals.jsonl, Slack thread in #agent-inbox)",
     "who": ["devin", "alex", "meagan"], "what": "One genuine approval of the acceptance-01 Day 1 pack, recorded through the gate.",
     "how": "bin/engine gate register ... then `approve <12 hex>` in the card thread"},
    {"id": "D6-private-tick", "rubric": ["D6"], "carrier": "gate ledger via qc/tick.py verify_tick",
     "who": ["devin", "alex", "meagan"], "what": "A person watches the whole final file with sound and approves the exact bytes: 'I looked for anything private'.",
     "how": "approval of final-9x16.mp4 bytes in the gate ledger (the same approval as B3)"},
    {"id": "E2-claims-tick", "rubric": ["E2"], "carrier": "engine product tick (Slack thread in #agent-inbox)",
     "who": ["devin", "alex", "meagan"], "what": "Approve the product film claims against the film.",
     "how": "bin/engine product tick request; reply `approve <digest>`; bin/engine product tick apply"},
    {"id": "C1-watchlist-approval", "rubric": ["C1"], "carrier": "engine intel watchlist approve (Slack thread)",
     "who": ["devin", "alex", "meagan"], "what": "Approve the 26-creator watchlist proposal.",
     "how": "reply `approve <digest>` in the card thread; bin/engine intel watchlist approve"},
]


def bound_files(root: Path, rec: dict, *, name: str | None = None) -> list[str]:
    """Every file a record binds: its named files plus every file its globs match now (a glob that matches nothing is
    reported as the glob itself, which is missing, so the record fails closed)."""
    root = Path(root)
    rec = record_spec(rec, name)
    out = list(rec.get("files", []))
    for g in rec.get("globs", []):
        hits = sorted(q.relative_to(root).as_posix() for q in root.glob(g) if q.is_file() and q.name != ".DS_Store")
        out += hits or [g]
    return sorted(set(out))


def missing_files(root: Path, rec: dict, *, name: str | None = None) -> list[str]:
    return [rel for rel in bound_files(root, rec, name=name) if not (Path(root) / rel).is_file()]


def blank_tick_cells(text: str) -> str:
    """claims.md with the person-tick column emptied: every table row keeps its id, claim, evidence and agent check, and only
    the last cell (where a person writes `[x] <name> <date>`) is cleared."""
    out = []
    for line in text.splitlines():
        if line.startswith("|") and not line.startswith("|---") and not line.lower().startswith("| id "):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 5:
                line = "| " + " | ".join(cells[:-1] + [""]) + " |"
        out.append(line)
    return "\n".join(out) + "\n"


def file_hash(root: Path, rec: dict, rel: str, *, name: str | None = None) -> str:
    """SHA-256 of a bound file. A file named by the record's `tickless` globs is hashed with its tick column blank, so the
    digest a person approves binds the claims themselves; the person's own ticks, written after the approval, do not void it.
    Every other byte of those files (the claim text, its evidence, the agent verdict, even an agent-written tick that
    was added before approval) still changes the digest."""
    rec, rel = record_spec(rec, name), _run_path(rel, name)
    p = Path(root) / rel
    if not p.is_file():
        return "missing"
    if any(fnmatch.fnmatchcase(rel, g) for g in rec.get("tickless", [])):
        return sha256_bytes(blank_tick_cells(p.read_text(encoding="utf-8")).encode("utf-8"))
    return sha256_file(p)


def digest_for(root: Path, rec: dict, *, name: str | None = None) -> str:
    name = _run_name(name)
    rec = record_spec(rec, name)
    files = {}
    for rel in bound_files(root, rec, name=name):
        files[rel] = file_hash(root, rec, rel, name=name)
    # the statement a person approves (`what`) and who may approve it are part of the digest: reword either and every earlier
    # reply stops matching, so a reply approves exactly the text shown on the card
    return sha256_json({"id": rec["id"], "rubric": rec["rubric"], "what": rec.get("what", ""), "who": sorted(rec.get("who", [])),
                        **({"acceptance": name} if name != ACCEPT else {}),
                        "files": dict(sorted(files.items()))})[:12]


def read_log(root: Path, *, name: str | None = None) -> list[dict]:
    p = Path(root) / _run_path(LOG, name)
    out = []
    try:
        for ln in p.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                try:
                    out.append(json.loads(ln))
                except ValueError:
                    continue
    except OSError:
        pass
    return out


@contextmanager
def _log_transaction(root: Path, *, name: str | None = None):
    """Serialize log replacements on a stable sidecar: atomic writes replace the log's inode."""
    path = Path(root) / _run_path(LOG, name)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.with_name(path.name + ".lock").open("a+") as lock:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(lock.fileno(), fcntl.LOCK_UN)


def _people(root: Path) -> dict:
    from gate import identity
    return identity.load(Path(root))


def _card_messages(root: Path, spec: dict, digest: str, ev: dict, reader: Reader | None, name: str) -> tuple[list[dict] | None, str]:
    """Authenticate the card before record/status grant authority to a reply. Never trust a handwritten card row."""
    from gate import carriers
    cards = [r for r in read_log(root, name=name) if r.get("kind") == "card"]
    if (str(ev.get("channel")) != CHANNEL or not ev.get("thread_ts") or
            not any(str(c.get("channel")) == CHANNEL and str(c.get("ts")) == str(ev["thread_ts"]) for c in cards)):
        return None, f"the reply must be in the thread of a logged card in {CHANNEL}"
    reader = reader or carriers.slack_replies
    try:
        messages = reader(CHANNEL, str(ev["thread_ts"]))
    except Exception as exc:
        return None, f"could not read the card thread from Slack: {exc}"
    parent = next((m for m in messages if str(m.get("ts")) == str(ev["thread_ts"])), None)
    if not parent or not parent.get("bot_id") or parent.get("edited"):
        return None, "the logged card has no unedited bot-authored Slack parent"
    text = str(parent.get("text", ""))
    if (not any(str(c.get("channel")) == CHANNEL and str(c.get("ts")) == str(ev["thread_ts"])
                and c.get("text_sha256") == sha256_bytes(text.encode("utf-8")) for c in cards)
            or text.splitlines()[:1] != [f"ZS marketing engine, {name}: records that only a person can make."]
            or _card_line(spec, digest) not in text.splitlines()):
        return None, "the Slack card does not match the logged request for this statement and digest"
    return messages, "card thread authenticated"


def verify_row(root: Path, row: dict, reader: Reader | None, people: dict | None = None, *, name: str | None = None) -> tuple[bool, str]:
    """Authenticate a reply and current bytes; record/status additionally enforce its registered card.

    Checks may use this primitive with synthetic readers for identity probes. Only status grants
    `recorded` authority, after authenticating the card and supplying that same Slack snapshot here.
    """
    from gate import carriers, identity
    name = _run_name(name)
    spec = next((r for r in records_for(name) if r["id"] == row.get("id")), None)
    if spec is None:
        return False, "no such record id in this verifier"
    try:
        people = people or _people(root)
    except Exception as exc:
        return False, f"people.json unreadable: {exc}"
    gone = missing_files(root, spec, name=name)
    if gone:
        return False, f"bound files are missing: {gone[:3]}"
    digest = digest_for(root, spec, name=name)
    if row.get("digest") != digest:
        return False, f"the bound files changed since the record (recorded {row.get('digest')}, now {digest})"
    ev = row.get("evidence") or {}
    person = row.get("person")
    if person not in spec["who"]:
        return False, f"{person!r} may not make this record (allowed: {spec['who']})"
    ok, why = carriers.verify_slack_evidence(people, dict(ev, expect={"short": digest}), reader=reader)
    if not ok:
        return False, why
    me = identity.person_by_slack(people, str(ev.get("user")))
    if me is None or me["id"] != person:
        return False, "the message author is not the recorded person"
    return True, "re-verified on Slack"


def status(root: Path, reader: Reader | None = None, *, offline: bool = False, name: str | None = None) -> dict[str, dict]:
    """id -> {state: recorded|outstanding|unverified|invalid, reason, digest}. `offline` skips Slack (tests, no network)."""
    root = Path(root)
    name = _run_name(name)
    log = read_log(root, name=name)
    out: dict[str, dict] = {}
    for spec in records_for(name):
        digest = digest_for(root, spec, name=name)
        rows = [r for r in log if r.get("kind") == "recorded" and r.get("id") == spec["id"]]
        if not rows:
            out[spec["id"]] = {"state": "outstanding", "reason": "no recorded decision", "digest": digest}
            continue
        row = rows[-1]
        if offline:
            out[spec["id"]] = {"state": "unverified", "reason": "offline: not re-read from Slack", "digest": digest}
            continue
        messages, why = _card_messages(root, spec, digest, row.get("evidence") or {}, reader, name)
        ok = messages is not None
        if ok:
            ok, why = verify_row(root, row, lambda ch, th: messages, name=name)
        if ok:
            out[spec["id"]] = {"state": "recorded", "reason": why, "digest": digest, "person": row.get("person")}
        else:
            state = "unverified" if "could not read" in why else "invalid"
            out[spec["id"]] = {"state": state, "reason": why, "digest": digest}
    return out


def record(root: Path, rec_id: str, *, channel: str, thread_ts: str, ts: str, reader: Reader | None = None,
           name: str | None = None) -> dict:
    """Write a `recorded` row from a human reply already in the thread. Raises ValueError with the reason otherwise."""
    from gate import identity
    root = Path(root)
    name = _run_name(name)
    spec = next((r for r in records_for(name) if r["id"] == rec_id), None)
    if spec is None:
        raise ValueError(f"unknown record id {rec_id}")
    gone = missing_files(root, spec, name=name)
    if gone:
        raise ValueError(f"refused: bound files are missing: {gone[:3]}")
    digest = digest_for(root, spec, name=name)
    msgs, why = _card_messages(root, spec, digest, {"channel": channel, "thread_ts": thread_ts}, reader, name)
    if msgs is None:
        raise ValueError(f"refused: {why}")
    people = _people(root)
    msg = next((m for m in msgs if str(m.get("ts")) == str(ts)), None)
    if msg is None:
        raise ValueError("that message is not in the thread")
    author = identity.classify(people, "slack_thread", msg)
    if not author.ok:
        raise ValueError(f"refused: {author.reason}")
    if author.person not in spec["who"]:
        raise ValueError(f"refused: {author.person} may not make {rec_id} (allowed: {spec['who']})")
    parsed = identity.parse_decision(msg.get("text"))
    if parsed != ("approve", digest):
        raise ValueError(f"refused: the reply must read exactly 'approve {digest}'")
    row = {"kind": "recorded", "id": rec_id, "rubric": spec["rubric"], "digest": digest, "person": author.person,
           "evidence": {"carrier": "slack_thread", "channel": channel, "thread_ts": str(thread_ts), "ts": str(ts),
                        "user": msg.get("user"), "text_sha256": sha256_bytes(str(msg.get("text", "")).encode("utf-8"))},
           "recorded_at": now()}
    ok, why = verify_row(root, row, lambda ch, th: msgs, people, name=name)
    if not ok:
        raise ValueError(f"refused: {why}")
    with _log_transaction(root, name=name):
        rows = read_log(root, name=name) + [row]
        _write(root, rows, name=name)
    return row


def ingest(root: Path, reader: Reader | None = None, *, name: str | None = None) -> list[str]:
    """Read the card thread and record every valid human reply `approve <digest>` found there. Returns the ids recorded."""
    from gate import carriers
    root = Path(root)
    name = _run_name(name)
    log = read_log(root, name=name)
    cards = [r for r in log if r.get("kind") == "card"]
    if not cards:
        return []
    card = cards[-1]
    reader = reader or carriers.slack_replies
    try:
        msgs = reader(card["channel"], str(card["ts"]))
    except Exception:
        return []
    done: list[str] = []
    st = status(root, reader=reader, name=name)
    for spec in records_for(name):
        if st[spec["id"]]["state"] == "recorded":
            continue
        digest = digest_for(root, spec, name=name)
        for m in msgs:
            text = str(m.get("text", ""))
            if digest in text.lower():
                try:
                    record(root, spec["id"], channel=card["channel"], thread_ts=str(card["ts"]), ts=str(m["ts"]), reader=reader, name=name)
                    done.append(spec["id"])
                    break
                except ValueError:
                    continue
    return done


def outstanding_from_files(root: Path, *, name: str | None = None) -> list[dict]:
    """Items each package left for a person: HUMAN-needed.json, human-open.json, c1-waiting.json and the H2 sheet."""
    root = Path(root)
    base = root / _run_path(O + "/", name)
    out: list[dict] = []
    for p in sorted(base.rglob("HUMAN-needed.json")) + sorted(base.rglob("human-open.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        rel = p.relative_to(root).as_posix()
        items = d.get("to_do") or d.get("items") or []
        pipe = p.relative_to(base).parts[0]
        for it in items:
            iid = it.get("id", "?")
            status_text = str(it.get("status", d.get("status", "OPEN"))).lower()
            if status_text.startswith(("done", "closed", "ok")):
                continue
            out.append({"kind": "outstanding", "id": f"{pipe}:{iid}", "rubric": [it["rubric"]] if it.get("rubric") else [],
                        "source": rel, "who": it.get("who") or it.get("supplies") or "a person",
                        "what": str(it.get("what", ""))[:400], "carrier": "own"})
    c1 = base / "intel" / "c1-waiting.json"
    if c1.is_file():
        d = json.loads(c1.read_text(encoding="utf-8"))
        if d.get("status") == "waiting_on_person":
            out.append({"kind": "outstanding", "id": "intel:C1-watchlist", "rubric": ["C1"], "source": c1.relative_to(root).as_posix(),
                        "who": "Alex, Meagan or Devin", "what": d.get("human_step", ""), "carrier": "own"})
    return out


def _write(root: Path, rows: list[dict], *, name: str | None = None) -> None:
    body = b"".join(canonical_json(r) + b"\n" for r in rows)
    atomic_write_bytes(Path(root) / _run_path(LOG, name), body)


def refresh(root: Path, reader: Reader | None = None, *, offline: bool = False, name: str | None = None) -> dict:
    """Keep recorded/card rows and custom pending items; regenerate this verifier's outstanding/external rows.
    Returns the per-record status."""
    root = Path(root)
    name = _run_name(name)
    with _log_transaction(root, name=name):
        old = read_log(root, name=name)
        managed = {r["id"] for r in RECORDS + EXTERNAL}
        keep = [r for r in old if r.get("kind") in ("recorded", "card") or
                (r.get("kind") == "outstanding" and r.get("id") not in managed and r.get("carrier") not in ("decisions", "own"))]
        st = status(root, reader=reader, offline=offline, name=name)
        rows = list(keep)
        for spec in records_for(name):
            s = st[spec["id"]]
            if s["state"] == "recorded":
                continue
            rows.append({"kind": "outstanding", "id": spec["id"], "rubric": spec["rubric"], "carrier": "decisions", "who": spec["who"],
                         "what": spec["what"], "how": f"reply exactly `approve {s['digest']}` in the card thread (#agent-inbox)",
                         "digest": s["digest"], "files": {rel: file_hash(root, spec, rel, name=name) for rel in bound_files(root, spec, name=name)},
                         "state": s["state"], "reason": s["reason"]})
        for ext in EXTERNAL:
            rows.append(dict(ext, kind="external", state="outstanding", what=ext["what"].replace(ACCEPT, name)))
        rows.extend(outstanding_from_files(root, name=name))
        _write(root, rows, name=name)
    return st


def _card_line(spec: dict, digest: str) -> str:
    return f"{spec['id']} ({', '.join(spec['rubric'])}; by {'/'.join(spec['who'])}): {spec['what']}  code: {digest}"


def card_text(root: Path, *, name: str | None = None) -> str:
    name = _run_name(name)
    st = status(Path(root), offline=True, name=name)
    lines = [f"ZS marketing engine, {name}: records that only a person can make.",
             "Reply in this thread with exactly `approve <code>` for each you accept. A typed name or a screenshot does not count.", ""]
    for spec in records_for(name):
        if st[spec["id"]]["state"] == "recorded":
            continue
        lines.append(_card_line(spec, st[spec["id"]]["digest"]))
    return "\n".join(lines)


def post_card(root: Path, *, name: str | None = None) -> dict:
    """Post one consolidated card to #agent-inbox (an internal channel) and store its ts in the log."""
    root = Path(root)
    name = _run_name(name)
    text = card_text(root, name=name)
    from _lib import envsafe
    p = subprocess.run([str(Path.home() / "bin" / "zs-slack"), "inbox", text], capture_output=True, text=True, timeout=60,
                       stdin=subprocess.DEVNULL, env=envsafe.tool_env())      # zs-slack fetches its own token from ZS Vault
    m = re.search(r"ts=([0-9.]+)", (p.stdout or "") + (p.stderr or ""))
    if p.returncode != 0 or not m:
        raise RuntimeError(f"the card was not posted: {(p.stdout or p.stderr).strip()[:200]}")
    row = {"kind": "card", "channel": CHANNEL, "ts": m.group(1), "posted_at": now(),
           "ids": [r["id"] for r in RECORDS], "text_sha256": sha256_bytes(text.encode())}
    with _log_transaction(root, name=name):
        _write(root, read_log(root, name=name) + [row], name=name)
    return row
