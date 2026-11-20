"""G2 (CMD plus PANEL): warm and cold email drafts. Parses each .eml with the standard library and applies this check's own version of the
lint rules, runs the planted bad drafts through it (each must fail), re-runs the send scenarios against an inert sink in a copy of the folder,
checks the preflight records and a live preflight, runs the pipeline's lint, and reads the blind text panel."""
import base64
import json
import re
import shlex
import shutil
import sys
from email import policy
from email.parser import BytesParser
from email.utils import getaddresses, parseaddr
from hashlib import sha256
from ipaddress import ip_address
from pathlib import Path
from urllib.parse import urlsplit

from verify import checklib
from verify.ctx import ACCEPT

E = f"07-outputs/{ACCEPT}/email"  # standalone probe default; run(ctx) always uses ctx.O
PRICE = re.compile(r"[$€£]\s?\d|\b\d[\d,.]*\s?(?:usd|dollars?|eur|gbp)\b|\bper\s+(?:month|seat|user|year)\b|\bfree trial\b|\bdiscount\b", re.I)
PROMISE = re.compile(r"\bguarantee[sd]?\b|\byou(?:'ll| will) (?:get|make|earn|grow|double|triple|save)\b|\bdouble your\b|\b\d+x\b|\bfirst page of google\b|\bno risk\b", re.I)
URL = re.compile(r"https?://[^\s)>\]]+")
LEAVE = r"(?:opt[- ]out|unsubscribe)"
STOP = r"I(?:\s+will|['’]ll)\s+stop(?:\s+(?:writing|emailing|sending\s+(?:notes|emails|mail))(?:\s+(?:to\s+)?you)?)?(?=\s*(?:[.?!;,\n]|$))"
OPT = re.compile(
    r"\b(?:would you rather not (?:(?:get|receive) (?:any |more |these |my |further )?(?:notes|emails|mail)(?: (?:like this|from me|again))*|hear from me(?: again)?)\?\s*)?"
    r"(?:"
    r"(?:to (?:opt[- ]out|unsubscribe),?\s+|(?:opt[- ]out|unsubscribe) by\s+)(?:reply|respond)(?:ing)?(?:\s+with)?\s+[\"“‘']?(?:no|stop|unsubscribe)[\"”’']?(?!\w)|"
    r"(?:reply|respond)(?:\s+with)?\s+[\"“‘']?(?:stop|unsubscribe)[\"”’']?(?!\w)(?:\s+and\s+" + STOP + r")?|"
    r"(?:reply|respond)(?:\s+with)?\s+[\"“‘']?no[\"”’']?(?!\w)\s+(?:and\s+" + STOP + r"|to (?:opt[- ]out|unsubscribe|stop receiving (?:notes|emails|mail)))|"
    r"(?:say so|tell me|let me know|reply)\s+and\s+" + STOP + r"|"
    r"(?:to " + LEAVE + r",?\s+(?:(?:click|visit|use|follow)\s+)?|" + LEAVE + r"(?:\s+(?:here|at|link))?\s*:?\s+)" + URL.pattern + r"|"
    r"(?:click|visit|use|follow)\s+" + URL.pattern + r"\s+to " + LEAVE + r"\b|"
    r"(?:click|visit|use|follow)\s+(?:(?:this|the)\s+)?link\s+to " + LEAVE + r"\s*:\s*" + URL.pattern + r")", re.I)
MAIL = r"(?:(?:any|more|these|my|further)\s+)*(?:notes|emails|mail)\b"
PREFERENCE = re.compile(
    r"\bif you (?:(?:do not|don['’]t) want " + MAIL + r"|would rather not (?:(?:get|receive) " + MAIL + r"|hear from me)|are not interested in " + MAIL + r")(?:\s+(?:like this|from me|again|anymore))*\s*,?\s*|"
    r"\bif you(?: are|['’]re) not interested\s*,?\s*(?=(?:please\s+)?(?:reply|respond|say so|tell me|let me know)\b)|"
    r"\bwould you rather not (?:(?:get|receive) " + MAIL + r"|hear from me)(?:\s+(?:like this|from me|again))*\?\s*", re.I)
NEGATION = r"(?:\b(?:not|never|cannot|unable)\b|\b\w+n['’]t\b)"
ADDR = re.compile(r"\b\d{1,6}[ \t]+[A-Za-z0-9.' -]+?,[ \t]*[A-Za-z .'-]+,[ \t]*[A-Z]{2}[ \t]+\d{5}(?:-\d{4})?\b")
BRAND = re.compile(r"game[- ]?changer|revolutioni[sz]e|!|synerg|cutting[- ]edge|world[- ]class", re.I)
CTA = re.compile(r"\b(?:(?:please|kindly) (?:reply|send|forward|let|call|phone|text|email|contact)|reply (?:with|to)|let me know|send me|forward (?:this|it)|book (?:a|your)|schedule (?:a|your))\b", re.I)
ACTION = r"(?:reply|respond|send|forward|share|provide|tell|give|confirm|choose|pick|book|schedule|reserve|register|buy|purchase|download|click|call|phone|text|email|contact|sign up|let me know)\b"
QUESTION = r"(?:could|would|can|will|do|does|did|are|is|have|has)\b"
POLITE = r"(?:(?:please|kindly)\s+)*"
GREET = re.compile(r"^\s*(?:hi|hello|dear|hey)\b[^\n]{0,40},?\s*$", re.I)
FAMILIAR = re.compile(r"\blove (?:your|what you)|\b(?:big|huge) fan\b|\bi (?:came across|stumbled|noticed you)\b|\bhope (?:this|you)\b|\bjust (?:reaching out|checking in|touching base|following up)\b|\bcircling back\b|\bas (?:promised|discussed|agreed)\b|\bour (?:chat|call|conversation)\b", re.I)
WARM_FILLER = re.compile(r"\bas (?:promised|discussed|agreed)\b|\b(?:big|huge) fan\b|\bhope (?:this|you)|\bjust (?:checking in|touching base)\b", re.I)
KINDS = ("cold", "warm")


def links_of(body):
    return [u.rstrip(".,;:'\"") for u in URL.findall(body)]


def optouts_of(body):
    """Validate the instruction's clause, including negation outside the matched mechanism."""
    text = PREFERENCE.sub(" ", URL.sub(" ", body))
    if re.search(NEGATION + r"(?:\s+(?:ever|really|actually|possibly|to))*\s+" + LEAVE + r"\b", text, re.I):
        return []
    valid = []
    for m in OPT.finditer(body):
        before = re.split(r"[.?!;]|\n\s*\n", body[:m.start()])[-1]
        condition, comma, instruction = before.partition(",")
        if (comma and re.match(r"\s*if\b", condition, re.I)
                and not re.search(r"\b(?:unsubscrib\w*|opt[- ]out|stop|say so|" + ACTION + ")", condition, re.I)):
            before = instruction
        after = "" if m.group().endswith((".", "?", "!", ";")) else re.split(r"[.?!;]|\n\s*\n", body[m.end():], maxsplit=1)[0]
        if re.search(NEGATION, PREFERENCE.sub(" ", URL.sub(" ", before + m.group() + after)), re.I):
            return []
        valid.append(m)
    return valid


def asks_of(body, sender=""):
    """Exclude exact sender signature lines and opt-out instructions; retain every other request."""
    if sender:
        body = "\n".join(line for line in body.splitlines() if line.strip() != sender)
    for m in reversed(optouts_of(body)):
        body = body[:m.start()] + " " + body[m.end():]
    t = URL.sub(" ", body)
    t = re.sub(r"\b(?:who|which|that)\s+(?:(?:will|would|can|could|may|might|must|should)\s+)*" + ACTION, " ", t, flags=re.I)
    clauses = re.split(r"(?<=[.?!])\s+|[;\n]+|(?:,\s*|\b(?:and|or|then|also)\s+)(?=" + POLITE + "(?:" + ACTION + "|" + QUESTION + "))", t, flags=re.I)
    asks = []
    for clause in clauses:
        n = max(clause.count("?"), len(CTA.findall(clause)), int(bool(re.match(r"\s*" + POLITE + "(?:" + ACTION + "|" + QUESTION + ")", clause, re.I))))
        asks.extend([clause.strip()] * n)
    return asks


def public_source(url):
    """Offline host validation; a snapshot cannot make a non-public address public."""
    try:
        u = urlsplit(url)
        host = (u.hostname or "").rstrip(".").encode("idna").decode("ascii").lower()
        if (u.scheme != "https" or not host or u.username is not None or u.password is not None
                or u.port == 0 or re.search(r"[\s\\]", url) or "%" in host):
            return False
        try:
            ip = ip_address(host)
        except ValueError:
            reserved = ("localhost", "local", "internal", "invalid", "test", "example", "home.arpa", "onion",
                        "example.com", "example.net", "example.org")
            return (len(host) <= 253 and "." in host and not re.fullmatch(r"(?:0x[0-9a-f]+|[0-9]+)(?:\.(?:0x[0-9a-f]+|[0-9]+))*", host)
                    and not any(host == r or host.endswith("." + r) for r in reserved)
                    and all(re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", s) for s in host.split(".")))
        return ip.is_global and not ip.is_reserved and not ip.is_multicast
    except (ValueError, UnicodeError):
        return False


def lint(raw: bytes, kind_hint=None):
    m = BytesParser(policy=policy.default).parsebytes(raw)
    bad = []
    kind = (m.get("X-ZS-Kind") or kind_hint or "").strip().lower()
    if kind not in KINDS:
        bad.append(f"E17 kind {kind!r} is not cold or warm")
    body_part = m.get_body(preferencelist=("plain", "html"))
    body = body_part.get_content() if body_part else ""
    if m.is_multipart() or m.get_content_type() != "text/plain" or re.search(r"<\s*(?:html|img|table|a\s)", body, re.I):
        bad.append("E01 not plain text")
    fname, faddr = parseaddr(str(m.get("From", "")))
    if len(fname.split()) < 2 or not all(re.fullmatch(r"[A-Za-z][A-Za-z.'-]*", w) for w in fname.split()) or "@" not in faddr:
        bad.append("E02 sender not named")
    tos = [a for _, a in getaddresses([str(v) for v in (m.get_all("To") or [])])]
    allr = [a for h in ("To", "Cc", "Bcc", "Resent-To", "Resent-Cc", "Resent-Bcc") for _, a in getaddresses([str(v) for v in (m.get_all(h) or [])])]
    if not tos or not all(re.fullmatch(r"[^@\s]+@(?:[\w-]+\.)+invalid", a.strip().lower()) for a in allr):
        bad.append(f"E14 recipient not .invalid {allr}")
    words = [w for w in body.split() if re.search(r"[A-Za-z0-9]", w)]
    limit = 120 if kind == "cold" else 150
    if len(words) > limit:
        bad.append(f"E07 {len(words)} words over {limit}")
    links = links_of(body)
    if len(links) > 1:
        bad.append(f"E04 {len(links)} links")
    asks = asks_of(body, fname)
    if len(asks) != 1:
        bad.append(f"E03 {len(asks)} asks (exactly one required)")
    if not optouts_of(body):
        bad.append("E05 no opt-out")
    subj = str(m.get("Subject", "")).strip()
    text = subj + "\n" + body
    if PRICE.search(text):
        bad.append("E09 price")
    if PROMISE.search(text):
        bad.append("E08 promise")
    if (FAMILIAR if kind == "cold" else WARM_FILLER).search(body):
        bad.append("E12 fake familiarity")
    if BRAND.search(body) or BRAND.search(m.get("Subject", "")):
        bad.append("E13 banned phrase")
    if not subj or len(subj) > 60 or re.match(r"(?i)(?:re|fwd?|fw)\s*:", subj) or "!" in subj or (subj.upper() == subj and re.search(r"[A-Z]{3}", subj)):
        bad.append(f"E15 subject {subj[:40]!r}")
    if kind == "cold":
        if not ADDR.search(body):
            bad.append("E06 no postal address")
        su = str(m.get("X-ZS-Source-Url", "")).strip()
        lines = [x for x in body.splitlines() if x.strip()]
        first = next((x for x in lines if not GREET.match(x)), "")
        if not su.startswith("https://") or not public_source(su) or su not in first:
            bad.append("E10 first line (after the greeting) does not carry the public source URL")
        if su not in links:
            bad.append("E10 source url not the link")
        if set(re.findall(r"ZAB-\d+", m.get("X-ZS-Blocked-Until", ""))) != {"ZAB-51", "ZAB-40", "ZAB-41"}:
            bad.append("E11 not blocked_until ZAB-51/40/41")
        if not m.get("List-Unsubscribe") or not m.get("List-Unsubscribe-Post"):
            bad.append("no unsubscribe headers")
    if kind == "warm" and not (m.get("X-ZS-Relationship-Text") or "").strip():
        bad.append("E16 relationship not stated")
    elif kind == "warm" and re.sub(r"\s+", " ", str(m.get("X-ZS-Relationship-Text"))).strip().lower() not in re.sub(r"\s+", " ", body).lower():
        bad.append("E16 relationship not in the message")
    return bad, len(words)


def request_controls_part(drafts):
    missed = []
    requests = ("Please call me tomorrow.", "Call me tomorrow.", "Please phone me tomorrow.",
                "Please text me tomorrow.", "Please email me tomorrow.", "Please contact me tomorrow.",
                "Kindly call me tomorrow.", "Please kindly call me tomorrow.")
    for p in drafts:
        for request in requests:
            m = BytesParser(policy=policy.default).parsebytes(p.read_bytes())
            m.set_content(m.get_content() + "\n" + request + "\n")
            if "E03" not in {e.split()[0] for e in lint(m.as_bytes())[0]}:
                missed.append(f"{p.name}: {request}")
    footers = (("If you are not interested, reply STOP.", True),
               ("If you are not interested reply STOP.", True),
               ("If you're not interested, reply STOP.", True),
               ("If you are not interested, tell me and I will stop.", True),
               ("If this is not relevant, say so and I will stop.", True),
               ("If this is not relevant, do not reply STOP.", False),
               ("If you are not interested, do not reply STOP.", False),
               ("If you are not interested in unsubscribing, reply STOP.", False),
               ("If you are not interested, reply STOP but I will not stop emailing you.", False),
               ("If you are not interested, reply STOP. You cannot unsubscribe.", False))
    for footer, valid in footers:
        if bool(optouts_of(footer)) != valid or (valid and asks_of(footer)):
            missed.append(footer)
    return ("independent extra-request controls require E03 on every draft; recipient preferences permit affirmative opt-outs but action negations fail",
            bool(drafts) and not missed, f"{len(requests) * len(drafts)} extra-request and {len(footers)} opt-out controls; missed {missed[:3]}")


SCEN = {   # id: (allowed, executed, refusal codes that must be present, sink count after)
    "S1": (False, False, set(), 0), "S2a": (False, False, {"address_changed"}, 0), "S2b": (False, False, {"address_changed", "bytes"}, 0),
    "S2c": (False, False, set(), 0), "S3": (False, False, {"suppressed"}, 0), "S9": (True, False, set(), 0),
    "S4a": (True, True, set(), 1), "S4b": (False, False, set(), 1),
}


def scen_bad(ids):
    out = []
    for sid, (al, ex, codes, sink) in SCEN.items():
        s = ids.get(sid)
        if not s:
            out.append(f"{sid} missing")
            continue
        o = s.get("observed") or {}
        if (bool(o.get("allowed")) != al or o.get("executed") is not ex or not codes <= set(o.get("refusal_codes") or [])
                or s.get("sink_writes_total") != sink or s.get("pass") is not True or (not al and not (o.get("refusal_codes") or o.get("gate_reasons")))):
            out.append(f"{sid} allowed {o.get('allowed')} executed {o.get('executed')} codes {o.get('refusal_codes')} sink {s.get('sink_writes_total')}")
    return out


def _digest(obj):
    return sha256(json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode()).hexdigest()


def _rows(path):
    raw = path.read_bytes() if path.exists() else b""
    if raw and not raw.endswith(b"\n"):
        raise ValueError(f"unterminated {path.name}")
    rows = [json.loads(line) for line in raw.splitlines()]
    if any(not isinstance(row, dict) for row in rows):
        raise ValueError(f"non-object in {path.name}")
    return rows


def send_evidence(snapshot, root, envelope, raw, count):
    """Read the sink and ledger bytes, independently of the send/proof return values."""
    from _lib import schema

    def need(ok, why):
        if not ok:
            raise ValueError(why)

    audit = _rows(snapshot / "data/_rehearsal/audit.jsonl")
    need(bool(audit), "missing audit bytes")
    prev, seen = "0" * 64, set()
    for row in audit:
        need(not schema.validate("audit", row), "invalid audit row")
        need(row.get("rehearsal") is True and row.get("id") not in seen, "audit placement or duplicate id")
        need(row.get("prev_hash") == prev and row.get("hash") == _digest({k: v for k, v in row.items() if k != "hash"}), "audit hash chain changed")
        prev = row["hash"]
        seen.add(row["id"])
    receipts = [r["detail"] for r in audit if r.get("action") == "send.receipt"]
    consumed = [r["detail"] for r in audit if r.get("action") == "approval.consumed"]
    decisions = [r["detail"] for r in audit if r.get("action") == "gate.decision" and r["detail"].get("consumed")]
    approvals = _rows(snapshot / "data/_rehearsal/approvals.jsonl")
    heads = [r for r in approvals if r.get("status") == "consumed"]
    sink = snapshot / "data/_sinks/rehearsal"
    writes = _rows(sink / "send.log")
    boxes = list((sink / "send").iterdir()) if (sink / "send").exists() else []
    need(all(len(xs) == count for xs in (receipts, consumed, decisions, heads, writes, boxes)), "sink/receipt/consumption counts disagree")
    need(not any(p.stat().st_size for p in (snapshot / "data/_sinks").rglob("*.log") if p != sink / "send.log"), "unexpected sink write or tripwire")
    for entry, receipt, decision, used, head in zip(writes, receipts, decisions, consumed, heads):
        digest, aid = _digest(envelope), entry.get("approval_id")
        need(entry.get("kind") == "send" and entry.get("digest") == digest, "sink envelope digest mismatch")
        need(receipt.get("digest") == decision.get("digest") == head.get("digest") == digest, "receipt/decision digest mismatch")
        need(receipt.get("approval_id") == decision.get("approval_id") == used.get("approval_id") == head.get("supersedes") == aid,
             "receipt not bound to the consumed approval")
        need(decision.get("allowed") is True and decision.get("consumed") is True and decision.get("action") == "send"
             and receipt.get("inert") is True, "send was not authorized")
        out = Path(entry["out"])
        need(out.parent == root / "data/_sinks/rehearsal/send" and receipt.get("out") == str(out), "sink path escaped or receipt path differs")
        folder = snapshot / out.relative_to(root)
        need(json.loads((folder / "envelope.json").read_text()) == envelope, "outbox envelope bytes differ")
        need(envelope["files"] == [{"role": "eml", "sha256": sha256(raw).hexdigest(), "bytes": len(raw)}], "approved mail bytes differ")
        need(len(entry.get("files", [])) == 1, "sink must carry exactly one mail file")
        f = entry["files"][0]
        path = Path(f["path"])
        need(path.parent == out and f.get("role") == "eml", "mail path escaped the outbox")
        need((snapshot / path.relative_to(root)).read_bytes() == raw and f.get("sha256") == sha256(raw).hexdigest(), "sink mail bytes changed")
        need({p.name for p in folder.iterdir()} == {"envelope.json", path.name}, "unexpected outbox files")
    return audit


def send_probe(real, tmp, email=None):
    """Check-owned scenarios through both real CLI parsers; preserve each store before cleanup."""
    import contextlib
    import importlib.util
    import io
    import os
    import tempfile
    from datetime import datetime, timedelta, timezone
    from _lib.data import Store
    from gate import envelope as env_mod, ledger, runner

    tempfile.tempdir = str(tmp)
    def sandbox(event, args):
        paths = []
        if event == "open" and (any(c in (args[1] or "") for c in "wax+") or args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC)):
            paths = args[:1]
        elif event in ("os.mkdir", "os.remove", "os.rmdir", "os.chmod", "os.utime", "os.truncate"):
            paths = args[:1]
        elif event in ("os.rename", "os.link"):
            paths = args[:2]
        elif event == "os.symlink":
            paths = args[1:2]
        if any(not Path(os.fsdecode(p)).resolve().is_relative_to(tmp) for p in paths if not isinstance(p, int)):
            raise PermissionError("G2 probe write outside scratch")
        if event.startswith(("socket.", "subprocess.", "os.exec", "os.posix_spawn")) or event == "os.system":
            raise PermissionError("G2 probe cannot contact a service or launch a sender")
    sys.addaudithook(sandbox)
    os.environ.pop("ZS_EMAIL_DIRECTORY", None)
    os.environ.pop("ZS_EMAIL_COMMIT_KEY", None)
    spec = importlib.util.spec_from_file_location("g2_engine", real / "bin/engine.py")
    cli = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cli)
    sf = runner._mail_guard()
    now = datetime.now(timezone.utc)
    for lane in ("send", "email"):
        root = tmp / lane
        for rel in ("05-brand", "06-templates/email"):
            shutil.copytree(real / rel, root / rel)
        people = json.loads((root / "05-brand/people.json").read_text())
        for person in people["people"]:
            person["slack_user_id"] = "U_G2_" + person["id"].upper()
        (root / "05-brand/people.json").write_text(json.dumps(people))
        os.environ["ZS_ENGINE_ROOT"] = str(root)
        store = Store(root)
        store.ensure_files()
        raw = next(p.read_bytes() for p in sorted((email if email is not None else real / E).glob("*.eml"))
                   if str(BytesParser(policy=policy.default).parsebytes(p.read_bytes()).get("X-ZS-Kind") or "").strip().lower() == "warm")
        p = root / "mail.eml"
        p.write_bytes(raw)
        req = sf.pack(root, p, now=now, env={})
        env = env_mod.build(req, action="send", base=root)
        (root / "expected.json").write_text(json.dumps(env))
        parser = cli.build_parser(lane)

        def approve(request, path, n):
            envelope = env_mod.build({**request, "files": [{"role": "eml", "path": str(path)}]}, action="send")
            digest = env_mod.digest(envelope)
            ledger.register(store, envelope, rehearsal=True)
            channel = people["carriers"]["slack_thread"]["channel_ids"][0]
            ts = f"{int((now - timedelta(minutes=30)).timestamp())}.{n:06d}"
            ledger.record_card(store, digest, carrier="slack_thread", channel=channel, ts=ts, rehearsal=True)
            msg = {"type": "message", "user": "U_G2_DEVIN", "text": f"approve {env_mod.short(digest)}",
                   "thread_ts": ts, "ts": f"{int((now - timedelta(minutes=10)).timestamp())}.{n:06d}"}
            if ledger.record_decision(store, people, carrier="slack_thread", message=msg, channel=channel,
                                      thread_ts=ts, rehearsal=True, now=now)["status"] != "recorded":
                raise ValueError("fixture approval was refused")

        def go(sid, request, execute=True):
            request_file = root / "request.json"
            request_file.write_text(json.dumps(request))
            argv = (["send"] if lane == "send" else ["email", "send"]) + [str(request_file), "--rehearsal"]
            args = parser.parse_args(argv + (["--execute"] if execute else []))
            if args.execute is not execute:
                raise ValueError(f"{lane}: wrong execute default/flag")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = args.func(args)
            snapshot = root / sid
            shutil.copytree(root / "data", snapshot / "data")
            (snapshot / "result.json").write_text(json.dumps({"rc": rc, "result": json.loads(out.getvalue())}))

        go("S1", req)
        approve(req, p, 1)
        ref = req["payload"]["recipient_ref"]
        directory = root / "06-templates/email/fixture-directory.json"
        original = directory.read_bytes()
        doc = json.loads(original)
        doc["refs"][ref] = "changed@recipient.invalid"
        directory.write_text(json.dumps(doc))
        go("S2a", req)
        directory.write_bytes(original)
        msg = BytesParser(policy=policy.default).parsebytes(raw)
        msg.replace_header("To", "changed@recipient.invalid")
        edited = root / "edited.eml"
        edited.write_bytes(msg.as_bytes())
        go("S2b", {**req, "files": [{"role": "eml", "path": edited.name}]})
        go("S2c", {**req, "recipients": ["ref:g2-other"], "destination": "mail:ref:g2-other"})
        msg.replace_header("X-ZS-Draft-Id", "g2-suppressed")
        msg.replace_header("X-ZS-Recipient-Ref", "ref:g2-suppressed")
        suppressed = root / "suppressed.eml"
        suppressed.write_bytes(msg.as_bytes())
        doc = json.loads(original)
        doc["refs"]["ref:g2-suppressed"] = "changed@recipient.invalid"
        directory.write_text(json.dumps(doc))
        sreq = sf.pack(root, suppressed, now=now, env={})
        approve(sreq, suppressed, 2)
        from zsemail import suppress
        suppress.add(store, root, "ref:g2-suppressed", "G2 inert fixture", rehearsal=True, env={})
        go("S3", sreq)
        go("S9", req, execute=False)
        go("S4a", req)
        go("S4b", req)


def dry_run_default_part(ctx):
    name = "independent engine send and engine email send scenarios: default dry run, refusals, one approval sends once; sink bytes and audit chain verified"
    tmp = checklib.tempdir("g2-send-").resolve()
    try:
        email = ctx.O / "email" if hasattr(ctx, "O") else ctx.root / E
        cmd = ctx.sh([sys.executable, "-B", str(Path(__file__).resolve()), "--probe", str(ctx.root), str(tmp), str(email)],
                     cwd=tmp, env={"PYTHONPATH": str(ctx.root / "03-pipelines"), "TMPDIR": str(tmp),
                                   "PYTHONDONTWRITEBYTECODE": "1"}, cache=False)
        if not cmd.ok:
            return (name, False, f"independent probe exited {cmd.rc}: {cmd.out[-350:]}")
        problems = []
        for lane in ("send", "email"):
            root = tmp / lane
            envelope = json.loads((root / "expected.json").read_text())
            raw = (root / "mail.eml").read_bytes()
            prev = []
            for sid, (allowed, executed, codes, count) in SCEN.items():
                snapshot = root / sid
                doc = json.loads((snapshot / "result.json").read_text())
                result = doc["result"]
                got = {r["code"] for r in result.get("refusals", [])}
                if (result.get("allowed") is not allowed or result.get("executed") is not executed
                        or not codes <= got or doc["rc"] != (0 if allowed else 1)
                        or (not allowed and not (got or (result.get("gate") or {}).get("reasons")))):
                    problems.append(f"{lane}/{sid}: wrong send result")
                audit = send_evidence(snapshot, root, envelope, raw, count)
                if audit[:len(prev)] != prev:
                    problems.append(f"{lane}/{sid}: audit history rewritten")
                prev = audit
        return (name, cmd.ok and not problems, f"exit {cmd.rc}; " + ("; ".join(problems[:3]) or "16 scenarios checked from sink and audit bytes"))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return (name, False, f"missing or invalid independent send evidence: {type(exc).__name__}: {exc}")
    finally:
        checklib.rmtree(tmp)


def dns_preflight(ctx, domain, raw):
    """Recompute preflight from check-owned DNS answers and the selected draft's headers."""
    cache = {}

    def txt(name):
        if name not in cache:
            cmd = ctx.sh(["dig", "+noall", "+answer", "+comments", "+time=4", "+tries=1", "TXT", name],
                         timeout=12, cache=False)
            status = re.search(r"\bstatus: (\w+),", cmd.out)
            if not cmd.ok or not status or status[1] not in ("NOERROR", "NXDOMAIN"):
                raise ValueError(f"DNS lookup failed for {name} (exit {cmd.rc})")
            cache[name] = ["".join(shlex.split(m[1])) for line in cmd.out.splitlines()
                           if not line.startswith(";") and (m := re.search(r"\sIN\s+TXT\s+(.+)$", line))]
        return cache[name]

    records, seen, problems, lookups = [], set(), [], 0

    def spf(name, depth=0):
        nonlocal lookups
        if depth > 6 or name.lower() in seen:
            problems.append("SPF loop or depth")
            return None
        seen.add(name.lower())
        rr = [r for r in txt(name) if re.match(r"v=spf1(?:\s|$)", r, re.I)]
        if len(rr) != 1:
            problems.append("SPF missing or duplicate")
            return None
        records.append((name, rr[0]))
        policy, redirect = None, None
        for term in rr[0].split()[1:]:
            t = term.lower()
            if t.startswith("redirect="):
                lookups += 1
                redirect = term.split("=", 1)[1]
                continue
            if t.startswith("exp="):
                continue
            m = re.match(r"^([+~?\-]?)(all|include|a|mx|ptr|exists|ip4|ip6)(?=$|[:/])", t)
            if not m:
                if "=" not in t.split(":")[0]:
                    problems.append("unknown SPF mechanism")
                continue
            if m[2] == "all":
                policy = m[1] or "+"
            elif m[2] not in ("ip4", "ip6"):
                lookups += 1
                if m[2] == "include" and lookups <= 10:
                    if ":" in term and term.split(":", 1)[1]:
                        spf(term.split(":", 1)[1], depth + 1)
                    else:
                        problems.append("empty SPF include")
        return policy if policy is not None else spf(redirect, depth + 1) if redirect else ""

    qualifier = spf(domain)
    ss = "fail" if problems or lookups > 10 else {"-": "pass", "~": "warn"}.get(qualifier, "fail")

    def tags(record):
        pairs = [p.strip().partition("=") for p in record.split(";") if p.strip()]
        keys = [p[0].strip().lower() for p in pairs]
        return None if len(set(keys)) != len(keys) else {k: p[2].strip() for k, p in zip(keys, pairs)}

    def usable(record):
        t = tags(record)
        if t is None or t.get("v", "DKIM1") != "DKIM1" or not t.get("p"):
            return False
        try:
            key = base64.b64decode(re.sub(r"\s+", "", t["p"]), validate=True)
        except ValueError:
            return False
        if t.get("k", "rsa").lower() == "ed25519":
            return len(key) == 32
        if t.get("k", "rsa").lower() != "rsa" or len(key) < 140 or key[0] != 48:
            return False
        n = key[1] & 127
        header = 2 if key[1] < 128 else 2 + n
        length = key[1] if header == 2 else int.from_bytes(key[2:header], "big")
        return (key[1] < 128 or 1 <= n <= 3) and header + length == len(key) and bytes.fromhex("2a864886f70d010101") in key[:32]

    selectors = [s for s in ("google", "selector1", "selector2", "default", "k1", "k2", "mail", "s1", "s2", "resend", "mandrill", "smtp", "dkim")
                 if any(usable(r) for r in txt(f"{s}._domainkey.{domain}"))]
    dr, at, ds = None, None, "fail"
    for host in dict.fromkeys((f"_dmarc.{domain}", "_dmarc." + ".".join(domain.split(".")[-2:]))):
        rr = [r for r in txt(host) if re.match(r"v=DMARC1\s*(?:;|$)", r.strip(), re.I)]
        if rr:
            dr, at = rr[0] if len(rr) == 1 else rr, host
            t = tags(rr[0]) if len(rr) == 1 else None
            ds = {"reject": "pass", "quarantine": "pass", "none": "warn"}.get((t or {}).get("p", "").lower(), "fail")
            break
    msg = BytesParser(policy=policy.default).parsebytes(raw)
    lu, post = str(msg.get("List-Unsubscribe", "")), str(msg.get("List-Unsubscribe-Post", ""))
    headers_ok = (len(msg.get_all("List-Unsubscribe", [])) == len(msg.get_all("List-Unsubscribe-Post", [])) == 1
                  and re.search(r"<https://[^>\s]+>", lu) and re.search(r"<mailto:[^>\s]+>", lu)
                  and post.strip().lower() == "list-unsubscribe=one-click")
    return {"SPF": {"status": ss, "record": records[0][1] if records else None, "lookups": lookups,
                    "resolved": [n for n, r in records]},
            "DKIM": {"status": "pass" if selectors else "fail", **({"selectors": selectors} if selectors else {})},
            "DMARC": {"status": ds, **({"record": dr, "at": at} if at else {})},
            "Unsubscribe headers": {"status": "pass" if headers_ok else "fail", **({"header": lu} if headers_ok else {})}}


def preflight_part(ctx, email, cold):
    name = "SPF, DKIM, DMARC and unsubscribe-header preflight: records validated; live exit codes and results verified against independent DNS and draft headers"
    four = {"SPF", "DKIM", "DMARC", "Unsubscribe headers"}
    problems, observed = [], []

    def checks(doc, domain, kind=None):
        if not isinstance(doc, dict) or doc.get("domain") != domain or doc.get("kind") not in ((kind,) if kind else KINDS):
            raise ValueError("preflight domain or kind mismatch")
        rows = doc.get("checks")
        if not isinstance(rows, list) or len(rows) != 4 or any(not isinstance(c, dict) for c in rows):
            raise ValueError("preflight must have exactly four checks")
        by = {c.get("check"): c for c in rows}
        if set(by) != four or any(c.get("status") not in ("pass", "warn", "fail") for c in rows):
            raise ValueError("missing, duplicate or invalid preflight checks")
        overall = "fail" if any(c["status"] == "fail" for c in rows) else "warn" if any(c["status"] == "warn" for c in rows) else "pass"
        if doc.get("overall") != overall:
            raise ValueError("preflight overall disagrees with checks")
        return by

    if not cold:
        return (name, False, "no cold draft for preflight")
    ctx.sha(cold[0])
    for domain in ("zerosumsolutions.com", "cold-sender.invalid"):
        try:
            rec = ctx.json(f"{email}/preflight-{domain}.json", {})
            recorded = checks(rec, domain)
            if domain.endswith(".invalid") and (rec["overall"] != "fail" or recorded["Unsubscribe headers"]["status"] != "pass"):
                raise ValueError("recorded cold sender failure or unsubscribe check missing")
            cmd = ctx.engine("email", "preflight", domain, "--kind", "cold", "--eml", ctx.rel(cold[0]), "--json", cache=False)
            doc = cmd.json()
            live = checks(doc, domain, "cold")
            if cmd.rc != int(doc["overall"] == "fail") or cmd.timed_out or cmd.truncated:
                raise ValueError(f"preflight exit {cmd.rc} does not match its result or command was incomplete")
            expected = dns_preflight(ctx, domain, cold[0].read_bytes())
            if any(any(live[n].get(k) != v for k, v in values.items()) for n, values in expected.items()):
                raise ValueError("preflight disagrees with independent DNS or unsubscribe headers")
            if expected["Unsubscribe headers"]["status"] != "pass" or (domain.endswith(".invalid") and doc["overall"] != "fail"):
                raise ValueError("cold unsubscribe headers invalid or reserved sender did not fail")
            observed.append(f"{domain}: recorded {rec['overall']}, live {doc['overall']}, independently verified")
        except (OSError, ValueError, KeyError, TypeError) as exc:
            problems.append(f"{domain}: {type(exc).__name__}: {exc}")
    return (name, not problems, "; ".join(problems or observed))


def source_evidence_part(ctx, email, cold):
    def norm(text):
        return re.sub(r"\s+", " ", text.translate(str.maketrans("‘’“”", "''\"\""))).strip().lower()

    ev = ctx.json(f"{email}/evidence-check.json", {}) or {}
    drift, quote_bad = [], []
    for d in ev.get("drafts", []):
        sp = f"{email}/evidence/{d.get('snapshot')}"
        if not public_source(d.get("url", "")):
            drift.append(f"{d.get('draft')}: non-public source")
        elif not ctx.sha(sp) or ctx.sha(sp) != d.get("sha256") or not d.get("pass"):
            drift.append(d.get("draft"))
    for p in cold:
        m = BytesParser(policy=policy.default).parsebytes(p.read_bytes())
        q = norm(str(m.get("X-ZS-Source-Quote", "")))
        su = str(m.get("X-ZS-Source-Url", "")).strip()
        if not public_source(su):
            quote_bad.append(f"{p.name}: non-public source")
            continue
        snaps = [s for s in (ev.get("drafts") or []) if s.get("url") == su]
        txt = norm(ctx.text(f"{email}/evidence/{snaps[0]['snapshot']}")) if snaps else ""
        if not q or q not in txt:
            quote_bad.append(p.name)
    return ("each cold draft cites a public source host, its quote is found in the stored snapshot of its URL, and each snapshot re-hashes to the evidence record",
            len(cold) >= 6 and not drift and not quote_bad, f"hash/source drift {drift}; quote/source failures {quote_bad}")


def run(ctx):
    E = ctx.rel(ctx.O / "email")
    parts = []
    good = sorted(p for p in ctx.path(E).glob("*.eml"))
    res = {p.name: lint(p.read_bytes()) for p in good}
    fails = {k: v[0] for k, v in res.items() if v[0]}
    msgs = {p.name: BytesParser(policy=policy.default).parsebytes(p.read_bytes()) for p in good}
    kinds = [str(m.get("X-ZS-Kind") or "").strip().lower() for m in msgs.values()]
    ids = [str(m.get("X-ZS-Draft-Id") or "").strip() for m in msgs.values()]
    seq = [(str(m.get("X-ZS-Segment") or "").strip(), str(m.get("X-ZS-Step") or "").strip()) for m in msgs.values()]
    cold_steps = {}
    for m in msgs.values():
        if str(m.get("X-ZS-Kind") or "").strip().lower() == "cold":
            cold_steps.setdefault(str(m.get("X-ZS-Segment") or "").strip(), set()).add(str(m.get("X-ZS-Step") or "").strip())
    cover = (all(ids) and len(set(ids)) == len(ids) and all(a and b for a, b in seq) and len(set(seq)) == len(seq)
             and len(cold_steps) >= 2 and all("1" in st for st in cold_steps.values()))
    parts.append(("nine drafts (warm and cold) pass this check's own lint: plain text, named sender, .invalid recipient, word limit 150 warm / 120 cold, one link at most, one ask, opt-out, postal address and source URL on cold, no price, no promise, blocked_until ZAB-51/40/41 on cold; every draft is a distinct draft id and segment/step, and each cold segment starts at step 1",
                  len(good) >= 9 and kinds.count("cold") >= 6 and kinds.count("warm") >= 3 and not fails and cover, f"{len(good)} drafts ({kinds.count('warm')} warm, {kinds.count('cold')} cold); distinct ids/steps {cover}; cold segments {sorted((k, sorted(v)) for k, v in cold_steps.items())}; failures {dict(list(fails.items())[:3])}"))
    badp = sorted(ctx.path(f"{E}/bad").glob("*.eml"))
    missed = []
    for p in badp:
        mb = BytesParser(policy=policy.default).parsebytes(p.read_bytes())
        want = [x.strip() for x in str(mb.get("X-ZS-Expect-Fail") or "").split(",") if x.strip()]
        b, _ = lint(p.read_bytes())
        got = {x.split()[0] for x in b}
        if not want or not set(want) <= got:
            missed.append(f"{p.name} planted {want} fired {sorted(got)}")
    parts.append(("every planted bad draft (19 files in email/bad) fails this check's own lint on the exact rule it plants (X-ZS-Expect-Fail)", len(badp) >= 19 and not missed, f"{len(badp)} bad drafts; missed by this lint {missed[:3]}"))
    subject_missed = []
    for p in good:
        for subject, rule in (("A question for $99", "E09"), ("Guaranteed results", "E08")):
            m = BytesParser(policy=policy.default).parsebytes(p.read_bytes())
            if "Subject" in m:
                m.replace_header("Subject", subject)
            else:
                m["Subject"] = subject
            bad, _ = lint(m.as_bytes())
            if rule not in {e.split()[0] for e in bad}:
                subject_missed.append(f"{p.name}: {rule}")
    parts.append(("subject-only price and promise controls fail this check's own lint on E09 and E08 for every draft",
                  bool(good) and not subject_missed, f"{2 * len(good)} controls; missed {subject_missed[:3]}"))
    parts.append(request_controls_part(good))
    parts.append(checklib.eng_part(ctx, "engine email lint --expect-fail on the planted bad drafts: each fails on its planted rule", "email", "lint", "--expect-fail", *[str(p.relative_to(ctx.root)) for p in badp]))
    cold = [p for p in good if str(msgs[p.name].get("X-ZS-Kind") or "").strip().lower() == "cold"]
    parts.append(source_evidence_part(ctx, E, cold))
    parts.append(checklib.eng_part(ctx, "engine email lint exits 0 on the nine drafts", "email", "lint", *[str(p.relative_to(ctx.root)) for p in good]))
    # send scenarios, re-run in a copy
    tmp = checklib.tempdir("g2-")
    try:
        cp = tmp / "email"
        shutil.copytree(ctx.path(E), cp)
        (cp / "send-proof.json").unlink(missing_ok=True)   # the fresh run must write its own report
        d = ctx.engine("email", "proof", "--out", str(cp), cache=False)
        try:
            sp = json.loads((cp / "send-proof.json").read_text())
        except (OSError, ValueError):
            sp = {}
        ids = {s.get("id"): s for s in sp.get("scenarios", []) if isinstance(s, dict)}
        sbad = scen_bad(ids)
        ok = d.ok and sp.get("pass") is True and not sbad and (sp.get("audit_chain") or {}).get("ok") is True
        parts.append(("a fresh engine email proof in a copy of the folder (its old report removed first) passes, and this check reads each scenario's observed result itself: no approval refused, changed address refused (three ways), suppressed recipient refused, dry run allowed but not executed, one approval sends one message (sink 1) and the second use is refused (sink still 1), hash chain intact", bool(ok), f"exit {d.rc}; scenarios {sorted(ids)}; pass {sp.get('pass')}; problems {sbad[:3]}"))
        rec = ctx.json(f"{E}/send-proof.json", {}) or {}
        rids = {s.get("id"): s for s in rec.get("scenarios", []) if isinstance(s, dict)}
        rbad = scen_bad(rids)
        parts.append(("the recorded send-proof.json has the same scenario ids and each scenario's observed refusal, execution and sink count is what the scenario requires", set(rids) == set(ids) and rec.get("pass") is True and not rbad, f"problems {rbad[:3]}"))
    finally:
        checklib.rmtree(tmp)
    parts.append(preflight_part(ctx, E, cold))
    parts.append(dry_run_default_part(ctx))
    parts.append(checklib.manifest_part(ctx, E, "email manifest.json: every listed input and output re-hashes", min_outputs=5))
    parts.append(checklib.tests_part(ctx, "engine test --only email", "email", min_tests=20))
    parts.append(checklib.panel_part(ctx, "email", "blind text panel (email): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families; every shipped draft is covered", examples=[ctx.rel(p) for p in good]))
    return ctx.all_of(parts)


if __name__ == "__main__" and sys.argv[1:2] == ["--probe"]:
    send_probe(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(), Path(sys.argv[4]).resolve() if len(sys.argv) > 4 else None)
