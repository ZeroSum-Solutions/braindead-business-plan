"""Read and build .eml drafts. Standard library only.

A draft is plain text, ASCII where possible, with the engine's own `X-ZS-*` headers that carry what the lint and the
send wrapper need (kind, step, recipient reference, public source, blocked_until). Those headers are stripped by the
mail tool at real send time; they never carry an address.
"""
from __future__ import annotations

import email
import email.policy
import email.utils
import hashlib
import json
import re
from dataclasses import dataclass, field
from pathlib import Path

BLOCKED_COLD = ["ZAB-51", "ZAB-40", "ZAB-41"]
URL_RE = re.compile(r"(?:https?://|www\.)[^\s<>\"')]+", re.I)


@dataclass
class Msg:
    raw: bytes
    sha256: str
    msg: email.message.EmailMessage
    body: str
    path: str | None = None
    notes: list[str] = field(default_factory=list)

    def h(self, name: str, default: str = "") -> str:
        v = self.msg.get(name)
        return str(v).strip() if v is not None else default

    @property
    def kind(self) -> str:
        return self.h("X-ZS-Kind").lower()

    @property
    def step(self) -> int:
        try:
            return int(self.h("X-ZS-Step", "1"))
        except ValueError:
            return 0

    @property
    def from_name(self) -> str:
        return email.utils.parseaddr(self.h("From"))[0]

    @property
    def from_addr(self) -> str:
        return email.utils.parseaddr(self.h("From"))[1].lower()

    @property
    def to_addrs(self) -> list[str]:
        return [a.lower() for _, a in email.utils.getaddresses(self.msg.get_all("To", []))]

    @property
    def lines(self) -> list[str]:
        return self.body.replace("\r\n", "\n").split("\n")

    @property
    def blocked_until(self) -> list[str]:
        v = self.h("X-ZS-Blocked-Until")
        return [x.strip() for x in v.split(",") if x.strip()]


def parse_bytes(raw: bytes, path: str | None = None) -> Msg:
    m = email.message_from_bytes(raw, policy=email.policy.default)
    body = ""
    notes: list[str] = []
    if m.is_multipart():
        notes.append("multipart message")
        part = m.get_body(preferencelist=("plain",))
        body = part.get_content() if part is not None else ""
    else:
        try:
            body = m.get_content() if m.get_content_maintype() == "text" else ""
        except Exception as exc:  # undecodable payload
            notes.append(f"body not decodable: {exc}")
    return Msg(raw=raw, sha256=hashlib.sha256(raw).hexdigest(), msg=m, body=body, path=path, notes=notes)


def parse(path: str | Path) -> Msg:
    p = Path(path)
    return parse_bytes(p.read_bytes(), str(p))


def words(text: str) -> list[str]:
    """Whitespace tokens that hold at least one letter or digit (a URL counts as one word)."""
    return [t for t in text.split() if re.search(r"[A-Za-z0-9]", t)]


def urls(text: str) -> list[str]:
    return [u.rstrip(".,;:") for u in URL_RE.findall(text)]


def host_of(url: str) -> str:
    m = re.match(r"(?:https?://)?([^/:?#]+)", url.strip(), re.I)
    return (m.group(1) if m else "").lower()


# ---- build -------------------------------------------------------------------------------------
def render_body(src: dict, footers: dict) -> str:
    """Paragraphs from the source, then the sign-off name, then the footer lines for the kind."""
    kind = src["kind"]
    parts = [p.strip() for p in src["body"]]
    sign = [src["from_name"]]
    foot = footers[kind]
    if kind == "cold":
        sign.append(foot["postal_address"]["value"])
    text = "\n\n".join(parts) + "\n\n" + "\n".join(sign) + "\n\n" + foot["opt_out"] + "\n"
    return text


def build(src: dict, footers: dict) -> bytes:
    """Deterministic .eml bytes for one draft source (same source, same bytes)."""
    kind = src["kind"]
    body = render_body(src, footers)
    m = email.message.EmailMessage(policy=email.policy.SMTP.clone(linesep="\n"))
    m["From"] = email.utils.formataddr((src["from_name"], src["from_addr"]))
    m["To"] = src["to"]
    m["Reply-To"] = src["from_addr"]
    m["Subject"] = src["subject"]
    m["Date"] = email.utils.format_datetime(__import__("datetime").datetime.fromisoformat(src["date"]))
    ident = hashlib.sha256((src["id"] + body).encode("utf-8")).hexdigest()[:20]
    m["Message-ID"] = f"<{ident}@zs-draft.invalid>"
    m["MIME-Version"] = "1.0"
    m["X-ZS-Draft-Id"] = src["id"]
    m["X-ZS-Kind"] = kind
    m["X-ZS-Segment"] = src["segment"]
    m["X-ZS-Step"] = str(src.get("step", 1))
    m["X-ZS-Recipient-Ref"] = src["recipient_ref"]
    if src.get("fixture", True):
        m["X-ZS-Fixture"] = "true"
    if kind == "cold":
        m["X-ZS-Blocked-Until"] = ", ".join(src.get("blocked_until", BLOCKED_COLD))
        s = src["source"]
        m["X-ZS-Source-Url"] = s["url"]
        m["X-ZS-Source-Quote"] = s["quote"]
        unsub = footers["cold"]["unsubscribe"]
        m["List-Unsubscribe"] = f"<{unsub['mailto']}>, <{unsub['https'].replace('{ref}', src['recipient_ref'].split(':')[-1])}>"
        m["List-Unsubscribe-Post"] = "List-Unsubscribe=One-Click"
    else:
        rel = src["relationship"]
        m["X-ZS-Relationship-Ref"] = rel["ref"]
        m["X-ZS-Relationship-Text"] = rel["text"]
    if src.get("expect_fail"):
        m["X-ZS-Expect-Fail"] = ", ".join(src["expect_fail"])
    m.set_content(body, subtype="plain", charset="utf-8", cte="7bit" if body.isascii() else "8bit")
    return m.as_bytes()


def load_footers(root: Path) -> dict:
    return json.loads((root / "06-templates" / "email" / "footers.json").read_text(encoding="utf-8"))
