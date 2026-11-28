"""Outreach log (spec 2.10, ZAB-145): one record of every draft, approval, send, reply, call and payment.

It RECORDS. It never sends mail and holds no address (R5, R7): contacts are opaque refs; the address lives only in
the private ZS_EMAIL_DIRECTORY file. The log is append-only JSONL in the evidence store, outside git.

Suppression: marketing-engine/03-pipelines/email/suppress.py writes through `_lib.data.Store`, whose data dir is
inside the ZAB tree, so prospect suppression rows are kept here instead, in <evidence>/outreach/suppression.jsonl
(contact_ref, plus an optional keyed hash `mailbox_tag` the caller computes with the engine's commit module).
"""
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path

from . import evidence

EVENTS = ("drafted", "approved", "sent", "reply", "call", "payment", "opt_out", "bounce")
SUPPRESSING = ("opt_out", "bounce")
FIELDS = ("ts", "event", "contact_ref", "warm", "relationship", "cell", "check_sha256", "message_sha256",
          "channel", "approver", "sender", "sender_domain", "note")
WARM_LIMIT = 150
_REF = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{0,63}$")
_SHA = re.compile(r"^[0-9a-f]{64}$")

# Draft lint: the warm rules of email/rules.py (E01 plain text, E04 one link, E05 opt-out, E07 150 words,
# E08 no promise, E09 no price), plus the Stage A first-note rules (asks permission, no attachment, no payment link).
_PROMISE = re.compile(
    r"\bguarantee[sd]?\b|\bpromis(?:e|es|ed|ing)\b|\bensure[sd]?\b|\b100\s?%|\brisk[- ]free\b|\bno risk\b|\bdefinitely\b"
    r"|\bwithout fail\b|\byou(?:'ll| will) (?:get|see|rank|earn|find|receive|win|grow|gain)\b", re.I)
_PRICE = re.compile(r"\b(?:prices?|pricing|priced|discounts?|costs?|fees?|rates?|quotes?|cheap|monthly)\b|[$€£]\s?\d", re.I)
_OPT_OUT = re.compile(r"\b(?:rather not|not interested|stop (?:writing|emailing|sending)|unsubscribe|opt[- ]out|"
                      r"no more (?:notes|emails|mail)|don't want|do not want|i(?:'ll| will) stop)\b", re.I)
_TAGS = re.compile(r"</?\s*(?:html|body|div|span|p|br|a|img|table|b|i|strong|em|style|script|h[1-6])\b[^>]*>", re.I)
_LINK = re.compile(r"https?://|www\.", re.I)
_ATTACH = re.compile(r"\b(?:attached|attachment|attaching|enclosed)\b", re.I)
_PERMISSION = re.compile(r"\b(?:can|may|could|would it be (?:ok|okay|alright) if) i\b[^?\n]{0,80}\?", re.I)
_PAY = re.compile(r"\b(?:pay(?:ment)?|invoice|checkout|stripe|buy)\b", re.I)


class OutreachError(Exception):
    pass


def lint_draft(text):
    """Return a list of findings (empty means the draft passes)."""
    out = []
    if _TAGS.search(text):
        out.append("E01 plain text only (HTML found)")
    if _ATTACH.search(text):
        out.append("E01 no attachment")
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
        out.append("no payment link or payment ask in a first note")
    if not _PERMISSION.search(text):
        out.append("first note must ask permission (for example: Can I send you a one-page check?)")
    return out


def sha256_text(text):
    return hashlib.sha256(text.encode()).hexdigest()


class Log:
    def __init__(self, base=None):
        self.base = Path(base) if base else evidence.root()
        self.path = self.base / "outreach" / "log.jsonl"
        self.suppression_path = self.base / "outreach" / "suppression.jsonl"

    def primary_domain(self):
        p = self.base / "config" / "studio.json"
        try:
            return (json.loads(p.read_text()).get("primary_domain") or "").lower() or "zerosumsolutions.com"
        except (OSError, ValueError):
            return "zerosumsolutions.com"

    def rows(self):
        return evidence.read_lines(self.path)

    def suppressed(self, contact_ref, mailbox_tag=None):
        for r in evidence.read_lines(self.suppression_path):
            if r.get("contact_ref") == contact_ref or (mailbox_tag and r.get("mailbox_tag") == mailbox_tag):
                return r
        return None

    def suppress(self, contact_ref, reason, mailbox_tag=None):
        if not _REF.match(contact_ref or ""):
            raise OutreachError(f"contact_ref must be an opaque reference, not an address: {contact_ref!r}")
        if self.suppressed(contact_ref, mailbox_tag):
            return False
        evidence.append_line(self.suppression_path, {
            "ts": _now(), "contact_ref": contact_ref, "reason": reason, "mailbox_tag": mailbox_tag})
        return True

    def _validate(self, row):
        ev = row.get("event")
        if ev not in EVENTS:
            raise OutreachError(f"event must be one of {', '.join(EVENTS)}")
        ref = row.get("contact_ref") or ""
        if not _REF.match(ref):
            raise OutreachError("contact_ref must be an opaque reference (letters, digits, . _ : -), never an address")
        for k in ("message_sha256", "check_sha256"):
            if row.get(k) and not _SHA.match(row[k]):
                raise OutreachError(f"{k} must be 64 hex characters")
        if ev in ("drafted", "approved", "sent") and not row.get("message_sha256"):
            raise OutreachError(f"a {ev} event needs message_sha256")
        if ev == "approved" and not (row.get("approver") or "").strip():
            raise OutreachError("an approved event needs a named approver")
        if ev == "sent":
            self._validate_sent(row)

    def _validate_sent(self, row):
        # Stage A rules, spec 2.10.
        ref = row["contact_ref"]
        if self.suppressed(ref, row.get("mailbox_tag")):
            raise OutreachError(f"contact {ref} is suppressed; send refused")
        if row.get("channel") != "email":
            raise OutreachError("channel must be email (no contact forms, no Instagram); send refused")
        domain = (row.get("sender_domain") or "").lower()
        if not domain:
            raise OutreachError("sender_domain is required on a sent event")
        if row.get("warm") is not True and domain == self.primary_domain():
            raise OutreachError(f"cold contact on the primary domain {domain}; send refused")
        ok = [r for r in self.rows() if r["event"] == "approved" and r.get("message_sha256") == row["message_sha256"]
              and r.get("contact_ref") == ref and (r.get("approver") or "").strip()]
        if not ok:
            raise OutreachError("no approved event with a named approver for this contact and message_sha256 (R5); send refused")

    def add(self, **fields):
        row = {k: fields.get(k) for k in FIELDS}
        row["ts"] = fields.get("ts") or _now()
        row["warm"] = bool(fields.get("warm"))
        row["note"] = fields.get("note") or ""
        extra = {"mailbox_tag": fields["mailbox_tag"]} if fields.get("mailbox_tag") else {}
        self._validate({**row, **extra})
        # One lock covers validate-then-append, so two writers cannot race an approval check.
        fd = os.open(self._lock_target(), os.O_RDWR | os.O_CREAT, 0o600)
        try:
            with evidence.locked(fd):
                self._validate({**row, **extra})
                evidence.append_line(self.path, row)
                if row["event"] in SUPPRESSING:
                    self.suppress(row["contact_ref"], row["event"], fields.get("mailbox_tag"))
        finally:
            os.close(fd)
        return row

    def _lock_target(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        return self.path.parent / ".log.lock"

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
    lg.add_argument("--message-file", default=None, help="draft text: hashed for message_sha256; linted on a drafted event")
    lg.add_argument("--channel", default=None)
    lg.add_argument("--approver", default=None)
    lg.add_argument("--sender", default=None)
    lg.add_argument("--sender-domain", default=None)
    lg.add_argument("--mailbox-tag", default=None, help="optional keyed hash of the canonical mailbox, for suppression")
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
                      "message_sha256", "channel", "approver", "sender", "sender_domain", "mailbox_tag", "note")}
            if args.message_file:
                text = Path(args.message_file).read_text()
                digest = sha256_text(text)
                if fields["message_sha256"] and fields["message_sha256"] != digest:
                    raise OutreachError("--message-sha256 does not match --message-file")
                fields["message_sha256"] = digest
                if args.event == "drafted":
                    findings = lint_draft(text)
                    if findings:
                        raise OutreachError("draft fails lint: " + "; ".join(findings))
            log.add(**fields)
            print(f"logged {args.event} for {args.contact_ref}")
        elif args.ocmd == "suppress":
            added = log.suppress(args.contact_ref, args.reason, args.mailbox_tag)
            print("suppressed" if added else "already suppressed")
        elif args.ocmd == "check":
            hit = log.suppressed(args.contact_ref, args.mailbox_tag)
            print(f"suppressed: {hit['reason']}" if hit else "not suppressed")
            return 1 if hit else 0
        else:
            print(table(log.report()))
    except (OutreachError, evidence.EvidenceError) as e:
        print(f"refused: {e}", file=sys.stderr)
        return 1
    return 0
