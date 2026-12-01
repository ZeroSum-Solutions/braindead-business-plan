"""Outreach log (spec 2.10, ZAB-145): one record of every draft, approval, send, reply, call and payment.

Threat model: one trusted user (Devin) on his own Mac. The risks are agent mistakes: a skipped approval step, a
suppressed contact, two of our processes racing. A hostile local process is out of scope.

It RECORDS. It never sends mail and holds no address (R5, R7): contacts are opaque refs; the address lives only in
the private ZS_EMAIL_DIRECTORY file. The log is append-only JSONL in the evidence store, outside git.

An `approved` event RECORDS that a person on the `approvers` allowlist (config/studio.json) approved one exact send.
It does not PROVE it: anyone who can run this tool can type that name. The real check is that a person runs the
approve command. An approval is bound to contact, message hash, channel, sender, sender domain, warm and approver,
and one `sent` event uses it up.

Suppression: marketing-engine/03-pipelines/email/suppress.py writes through `_lib.data.Store`, whose data dir is
inside the ZAB tree, so prospect suppression is kept here. An opt_out or bounce event IS the suppression (one
line). `suppress` adds a manual row. Identity is contact_ref plus every 64-hex `mailbox_tag` ever logged for it;
resolving mailboxes through the engine is a follow-up.
"""
import hashlib
import json
import os
import re
import sys
import time
import uuid
from pathlib import Path

from . import evidence

EVENTS = ("drafted", "approved", "sent", "reply", "call", "payment", "opt_out", "bounce")
SUPPRESSING = ("opt_out", "bounce")
FIELDS = ("ts", "event", "contact_ref", "warm", "relationship", "cell", "check_sha256", "message_sha256",
          "channel", "approver", "sender", "sender_domain", "note", "mailbox_tag", "approval_id", "lint")
WARM_LIMIT = 150
_REF = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,63}")
_SHA = re.compile(r"[0-9a-f]{64}")
_TS = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z")
_LABEL = re.compile(r"[a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?")
_EMAILISH = re.compile(r"[^\s@]+@[^\s@]+\.[^\s@]+")
_FREE = ("relationship", "cell", "note", "sender", "approver")

# Draft lint: the warm rules of email/rules.py that can be copied without the engine. Not copied: E02 signature
# match, E03 one-ask count, E12 fake familiarity, E13 brand and voice files, E15 subject rules, E16 relationship
# reference, E17 headers, MIME parsing beyond the header check below.
_PROMISE = re.compile(
    r"\bguarantee[sd]?\b|\bpromis(?:e|es|ed|ing)\b|\bensure[sd]?\b|\b100\s?%|\brisk[- ]free\b|\bno risk\b|\bdefinitely\b"
    r"|\bcertain(?:ly)?\b|\bwithout fail\b"
    r"|\b(?:we|i)(?:'ll| will) (?:get|make|bring|boost|grow|rank|double|increase|deliver|fix|help you (?:get|win|rank|grow))\b"
    r"|\byou(?:'ll| will) (?:get|see|rank|earn|find|receive|win|grow|gain)\b"
    r"|\bwill (?:rank|appear|show up|be (?:named|recommended|cited|found|listed))\b"
    r"|\b(?:in|within)\s+(?:just\s+)?\d+\s*(?:minutes?|hours?|days?|weeks?|months?)\b", re.I)
_PRICE = re.compile(r"\b(?:prices?|pricing|priced|discounts?|costs?|costing|fees?|rates?|quotes?|afford(?:able)?|cheap|monthly)\b|[$€£]\s?\d", re.I)
_OPT_OUT = re.compile(r"\b(?:rather not|not interested|stop (?:writing|emailing|sending)|unsubscribe|opt[- ]out|"
                      r"no more (?:notes|emails|mail)|don't want|do not want|i(?:'ll| will) stop)\b", re.I)
_TAGS = re.compile(r"</?\s*(?:html|body|div|span|p|br|a|img|table|b|i|strong|em|style|script|h[1-6])\b[^>]*>", re.I)
_LINK = re.compile(r"https?://\S+|\bwww\.\S+|(?<![@\w.-])(?:[a-z0-9-]+\.)+(?:com|net|org|io|co|ai|app|dev|biz|info|us|me|shop|studio|design|example)\b(?:/\S*)?", re.I)
_ATTACH = re.compile(r"\b(?:attached|attachment|attaching|enclosed)\b|^content-(?:disposition|type):|^mime-version:", re.I | re.M)
_PERMISSION = re.compile(r"\b(?:can|may|could|would it be (?:ok|okay|alright) if) i\b[^?\n]{0,80}\?", re.I)
_PAY = re.compile(r"\b(?:pay(?:ment)?|invoice|checkout|stripe|buy)\b", re.I)


class OutreachError(Exception):
    pass


def lint_draft(text, first_contact=True):
    """Return a list of findings (empty means the draft passes)."""
    out = []
    if _TAGS.search(text):
        out.append("E01 plain text only (HTML found)")
    if _ATTACH.search(text):
        out.append("E01 no attachment or MIME headers")
    if len(_LINK.findall(text)) > 1:
        out.append("E04 one link at most")
    if not _OPT_OUT.search(text):
        out.append("E05 an opt-out line is required")
    if len(text.split()) > WARM_LIMIT:
        out.append(f"E07 over {WARM_LIMIT} words")
    if _PROMISE.search(text):
        out.append("E08 no promise")
    if _PRICE.search(text):
        out.append("E09 no price")
    if _PAY.search(text):
        out.append("no payment link or payment ask in a note")
    if first_contact and not _PERMISSION.search(text):
        out.append("first note must ask permission (for example: Can I send you a one-page check?)")
    return out


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def canon_domain(value):
    """Lowercase, IDNA, no trailing dot; raises on anything that is not a plain host name."""
    if not isinstance(value, str) or not value.strip():
        raise OutreachError("domain missing")
    v = value.strip().lower().rstrip(".")
    try:
        v = v.encode("idna").decode("ascii")
    except UnicodeError:
        raise OutreachError(f"invalid domain {value!r}")
    labels = v.split(".")
    if len(v) > 253 or len(labels) < 2 or not all(_LABEL.fullmatch(x) for x in labels):
        raise OutreachError(f"invalid domain {value!r}")
    return v


def contact_groups(rows, extra=None):
    """Union-find over contact refs and mailbox tags: contacts linked by any logged event form one group.
    Returns find(("r", contact_ref)) -> group root. `extra` is one more (contact_ref, mailbox_tag) pair."""
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for ref, tag in [(r.get("contact_ref"), r.get("mailbox_tag")) for r in rows] + ([extra] if extra else []):
        if ref:
            find(("r", ref))
        if ref and tag:
            parent[find(("r", ref))] = find(("t", tag))
    return find


class Log:
    def __init__(self, base=None):
        self.base = evidence.check_root(base) if base is not None else evidence.root()
        if not self.base.is_dir():
            raise OutreachError(f"evidence root {self.base} does not exist; run `python3 -m zs_aeo evidence init`")
        self.dir = evidence.safe_dir(self.base, "outreach")
        self.path = self.dir / "log.jsonl"
        self.suppression_path = self.dir / "suppression.jsonl"

    # ---- policy ----
    def policy(self):
        p = self.base / "config" / "studio.json"
        try:
            cfg = json.loads(p.read_bytes())
        except (OSError, ValueError):
            raise OutreachError("config/studio.json is missing or unreadable; run `python3 -m zs_aeo evidence init`")
        if not isinstance(cfg, dict):
            raise OutreachError("invalid studio policy")
        primary = canon_domain(cfg.get("primary_domain"))
        ap = cfg.get("approvers")
        if not isinstance(ap, list) or not all(isinstance(a, str) and a.strip() for a in ap):
            raise OutreachError("invalid studio policy: approvers must be a list of names")
        return primary, {a.strip().casefold() for a in ap}

    # ---- reading ----
    def rows(self):
        return evidence.read_lines(self.path)

    def _known(self, rows):
        return rows + evidence.read_lines(self.suppression_path)

    def suppressed(self, contact_ref, mailbox_tag=None, rows=None):
        """The suppressing row for this contact, or None. Suppression is transitive: contact refs and mailbox tags
        linked by any logged event form a group, and a group is suppressed when any member is."""
        allrows = self._known(self.rows() if rows is None else rows)
        find = contact_groups(allrows, (contact_ref, mailbox_tag))
        hits = {}
        for r in allrows:
            if r.get("event", "suppress") in SUPPRESSING + ("suppress",) and r.get("contact_ref"):
                hits.setdefault(find(("r", r["contact_ref"])), r)
        return hits.get(find(("r", contact_ref)))

    # ---- writing: everything runs under one log lock ----
    def _locked(self):
        return evidence.dir_lock(self.dir, name=".log.lock")

    def suppress(self, contact_ref, reason, mailbox_tag=None):
        contact_ref, tag = self._ref(contact_ref), self._tag(mailbox_tag)
        if not isinstance(reason, str) or not reason.strip():
            raise OutreachError("a suppression needs a reason")
        self._free("reason", reason)
        with self._locked():
            for r in self._known(self.rows()):
                if r.get("event", "suppress") in SUPPRESSING + ("suppress",) and r.get("contact_ref") == contact_ref \
                        and r.get("mailbox_tag") == tag:
                    return False   # this exact (contact, tag) pair is already recorded; a new tag is recorded
            evidence.append_line(self.suppression_path, {
                "ts": _now(), "event": "suppress", "contact_ref": contact_ref, "reason": reason, "mailbox_tag": tag})
            return True

    @staticmethod
    def _ref(v):
        if not isinstance(v, str) or not _REF.fullmatch(v):
            raise OutreachError("contact_ref must be an opaque reference (letters, digits, . _ : -), never an address")
        return v

    @staticmethod
    def _tag(v):
        if v is None or v == "":
            return None
        if not isinstance(v, str) or not _SHA.fullmatch(v):
            raise OutreachError("mailbox_tag must be a 64-character lowercase hex digest")
        return v

    @staticmethod
    def _free(name, v):
        if v is not None and (not isinstance(v, str) or _EMAILISH.search(v)):
            raise OutreachError(f"{name} must be text without an email address")

    def add(self, **fields):
        unknown = set(fields) - set(FIELDS) - {"message_bytes"}
        if unknown:
            raise OutreachError(f"unknown field(s): {', '.join(sorted(unknown))}")
        event = fields.get("event")
        if event not in EVENTS:
            raise OutreachError(f"event must be one of {', '.join(EVENTS)}")
        warm = fields.get("warm", False)
        if not isinstance(warm, bool):
            raise OutreachError("warm must be true or false")
        row = {k: fields.get(k) for k in FIELDS}
        row["warm"] = warm
        row["note"] = fields.get("note") or ""
        ts = fields.get("ts") or _now()
        if not isinstance(ts, str) or not _TS.fullmatch(ts):
            raise OutreachError("ts must look like 2026-12-01T10:00:00Z")
        try:
            time.strptime(ts, "%Y-%m-%dT%H:%M:%SZ")
        except ValueError:
            raise OutreachError(f"ts is not a real date: {ts}")
        row["ts"] = ts
        row["contact_ref"] = self._ref(fields.get("contact_ref"))
        row["mailbox_tag"] = self._tag(fields.get("mailbox_tag"))
        for k in ("message_sha256", "check_sha256"):
            if row[k] is not None and (not isinstance(row[k], str) or not _SHA.fullmatch(row[k])):
                raise OutreachError(f"{k} must be 64 lowercase hex characters")
        for k in _FREE:
            self._free(k, row[k])
        mb = fields.get("message_bytes")
        if mb is not None:
            if not isinstance(mb, (bytes, bytearray)):
                raise OutreachError("message_bytes must be bytes")
            mb = bytes(mb)
            digest = sha256_bytes(mb)
            if row["message_sha256"] and row["message_sha256"] != digest:
                raise OutreachError("message_sha256 does not match the message bytes")
            row["message_sha256"] = digest
        with self._locked():
            rows = self.rows()
            self._check(row, mb, rows)
            evidence.append_line(self.path, row)
        return row

    def _check(self, row, message_bytes, rows):
        ev, ref = row["event"], row["contact_ref"]
        if ev in ("drafted", "approved", "sent"):
            if not row["message_sha256"]:
                raise OutreachError(f"a {ev} event needs the message")
            if not isinstance(row["channel"], str):
                raise OutreachError(f"a {ev} event needs a channel")
        if ev == "drafted":
            if message_bytes is None:
                raise OutreachError("a drafted event needs the message text so it can be linted")
            try:
                text = message_bytes.decode("utf-8")
            except UnicodeDecodeError:
                raise OutreachError("message is not UTF-8 text")
            first = not any(r["event"] == "sent" and r["contact_ref"] == ref for r in rows)
            findings = lint_draft(text, first_contact=first)
            if findings:
                raise OutreachError("draft fails lint: " + "; ".join(findings))
            row["lint"] = "passed"
            return
        if ev in ("approved", "sent"):
            row["sender_domain"] = canon_domain(row["sender_domain"])
            if row["channel"] != "email":
                raise OutreachError("channel must be email (no contact forms, no Instagram)")
            if not (row["sender"] or "").strip():
                raise OutreachError(f"a {ev} event needs a sender")
            if not any(r["event"] == "drafted" and r.get("lint") == "passed" and r["contact_ref"] == ref
                       and r["message_sha256"] == row["message_sha256"] for r in rows):
                raise OutreachError("no linted draft for this contact and message_sha256; draft it first")
        if ev == "approved":
            _, approvers = self.policy()
            if not approvers:
                raise OutreachError("no approvers configured in config/studio.json; approval refused")
            if (row["approver"] or "").strip().casefold() not in approvers:
                raise OutreachError("approver is not on the configured approver list")
            row["approval_id"] = uuid.uuid4().hex
        elif ev == "sent":
            self._check_sent(row, rows)

    def _check_sent(self, row, rows):
        ref = row["contact_ref"]
        primary, approvers = self.policy()
        if self.suppressed(ref, row["mailbox_tag"], rows):
            raise OutreachError(f"contact {ref} is suppressed; send refused")
        domain = row["sender_domain"]
        if row["warm"] is not True and (domain == primary or domain.endswith("." + primary)):
            raise OutreachError(f"cold contact on the primary domain {domain}; send refused")
        used = {r.get("approval_id") for r in rows if r["event"] == "sent"}
        want = row.get("approval_id")
        if want is not None and (not isinstance(want, str) or not want.strip()):
            raise OutreachError("approval_id is empty; name an approval or leave it out")
        keys = ("contact_ref", "message_sha256", "channel", "sender", "sender_domain", "warm")
        given = (row.get("approver") or "").strip().casefold()
        cands = [r for r in rows if r["event"] == "approved" and r.get("approval_id")
                 and all(r.get(k) == row[k] for k in keys)
                 and (r.get("approver") or "").strip().casefold() in approvers
                 and (want is None or r["approval_id"] == want)
                 and (not given or given == (r["approver"] or "").strip().casefold())]
        if not cands:
            raise OutreachError("no approval that matches contact, message, channel, sender, sender domain, warm and approver (R5); send refused")
        free = [r for r in cands if r["approval_id"] not in used]
        if not free:
            raise OutreachError("the approval was already used; each send needs its own approval")
        row["approval_id"] = free[0]["approval_id"]
        row["approver"] = free[0]["approver"]

    def report(self):
        """Counts by ISO week: list of (week, {event: n})."""
        weeks = {}
        for r in self.rows():
            t = time.strptime(r["ts"], "%Y-%m-%dT%H:%M:%SZ")
            wk = f"{time.strftime('%G', t)}-W{time.strftime('%V', t)}"
            counts = weeks.setdefault(wk, {})
            counts[r["event"]] = counts.get(r["event"], 0) + 1
        return sorted(weeks.items())


def _now():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def table(report):
    cols = ["week", "drafted", "approved", "sent", "replies", "calls", "payments"]
    key = {"replies": "reply", "calls": "call", "payments": "payment"}
    lines = ["  ".join(f"{c:>8}" if i else f"{c:<9}" for i, c in enumerate(cols))]
    for week, counts in report:
        cells = [counts.get(key.get(c, c), 0) for c in cols[1:]]
        lines.append("  ".join([f"{week:<9}"] + [f"{n:>8}" for n in cells]))
    return "\n".join(lines)


def add_arguments(ap):
    sub = ap.add_subparsers(dest="ocmd", required=True)
    lg = sub.add_parser("log", help="append one event (refusals exit 1 and write nothing)")
    lg.add_argument("--event", required=True, choices=EVENTS)
    lg.add_argument("--contact-ref", required=True, help="opaque ref; the address lives only in ZS_EMAIL_DIRECTORY")
    lg.add_argument("--warm", action="store_true")
    lg.add_argument("--relationship", default="")
    lg.add_argument("--cell", default=None)
    lg.add_argument("--check-sha256", default=None)
    lg.add_argument("--message-sha256", default=None)
    lg.add_argument("--message-file", default=None, help="the exact message bytes: hashed; linted on a drafted event")
    lg.add_argument("--channel", default=None)
    lg.add_argument("--approver", default=None)
    lg.add_argument("--approval-id", default=None)
    lg.add_argument("--sender", default=None)
    lg.add_argument("--sender-domain", default=None)
    lg.add_argument("--mailbox-tag", default=None, help="optional 64-hex keyed digest of the canonical mailbox")
    lg.add_argument("--note", default="")
    sp = sub.add_parser("suppress", help="add a contact to the suppression list")
    sp.add_argument("--contact-ref", required=True)
    sp.add_argument("--reason", required=True)
    sp.add_argument("--mailbox-tag", default=None)
    ck = sub.add_parser("check", help="exit 1 when the contact is suppressed")
    ck.add_argument("--contact-ref", required=True)
    ck.add_argument("--mailbox-tag", default=None)
    sub.add_parser("report", help="counts by week")


def run(args):
    try:
        log = Log()
        if args.ocmd == "log":
            fields = {k: getattr(args, k) for k in ("event", "contact_ref", "warm", "relationship", "cell", "check_sha256",
                      "message_sha256", "channel", "approver", "approval_id", "sender", "sender_domain", "mailbox_tag", "note")}
            if args.message_file:
                data = Path(args.message_file).read_bytes()
                if args.event == "drafted":
                    fields["message_bytes"] = data
                else:
                    digest = sha256_bytes(data)
                    if fields["message_sha256"] and fields["message_sha256"] != digest:
                        raise OutreachError("--message-sha256 does not match --message-file")
                    fields["message_sha256"] = digest
            row = log.add(**fields)
            extra = f" approval_id={row['approval_id']}" if args.event == "approved" else ""
            print(f"logged {args.event} for {args.contact_ref}{extra}")
        elif args.ocmd == "suppress":
            print("suppressed" if log.suppress(args.contact_ref, args.reason, args.mailbox_tag) else "already suppressed")
        elif args.ocmd == "check":
            hit = log.suppressed(Log._ref(args.contact_ref), Log._tag(args.mailbox_tag))
            print(f"suppressed: {hit.get('reason') or hit.get('event')}" if hit else "not suppressed")
            return 1 if hit else 0
        else:
            print(table(log.report()))
    except (OutreachError, evidence.EvidenceError, OSError) as e:
        print(f"refused: {e}", file=sys.stderr)
        return 1
    return 0
