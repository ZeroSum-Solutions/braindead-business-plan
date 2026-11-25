"""Recipient directory and the keyed commitment that detects a changed address.

A draft names a recipient by reference (`ref:...`), never by address. The address lives in a private directory
outside this repo (env ZS_EMAIL_DIRECTORY, a JSON file {"refs": {ref: address}}). The approval binds a commitment:

    commitment = HMAC-SHA256(key, canonical{recipient_ref, address (lowercase), eml_sha256})

At send time the wrapper resolves the ref again and recomputes the commitment. If the address in the directory
or in the To header changed after the approval, the commitment differs and the send is refused.

The key comes from the environment (ZS_EMAIL_COMMIT_KEY, set through `zsvault run --env`). The fixed fixture key
below is accepted only when every address involved ends in `.invalid`, so it can never protect a real address.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import os
from pathlib import Path

FIXTURE_KEY = b"zs-email-fixture-key-not-a-secret-rehearsal-only"
ENV_KEY = "ZS_EMAIL_COMMIT_KEY"
ENV_DIR = "ZS_EMAIL_DIRECTORY"


class DirectoryError(Exception):
    pass


def is_fixture_address(addr: str) -> bool:
    return addr.lower().endswith(".invalid")


def load_directory(root: Path, env: dict | None = None) -> tuple[dict, str]:
    """Return ({ref: address}, source). The private file wins; the fixture directory is the fallback."""
    env = os.environ if env is None else env
    p = env.get(ENV_DIR)
    if p:
        f = Path(p)
        if not f.is_file():
            raise DirectoryError(f"{ENV_DIR} points at a missing file")
        return json.loads(f.read_text(encoding="utf-8"))["refs"], "private-directory"
    f = root / "06-templates" / "email" / "fixture-directory.json"
    return json.loads(f.read_text(encoding="utf-8"))["refs"], "fixture-directory"


def resolve(root: Path, ref: str, env: dict | None = None) -> tuple[str, str]:
    refs, source = load_directory(root, env)
    if ref not in refs:
        raise DirectoryError(f"{ref} is not in the {source}")
    return refs[ref].strip().lower(), source


def key_for(address: str, env: dict | None = None) -> bytes:
    env = os.environ if env is None else env
    k = env.get(ENV_KEY)
    if k:
        return k.encode("utf-8")
    if is_fixture_address(address):
        return FIXTURE_KEY
    raise DirectoryError(f"no {ENV_KEY}: a real address cannot be committed without the key from ZS Vault")


def commitment(recipient_ref: str, address: str, eml_sha256: str, env: dict | None = None) -> str:
    address = address.strip().lower()
    msg = json.dumps({"recipient_ref": recipient_ref, "address": address, "eml_sha256": eml_sha256},
                     sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hmac.new(key_for(address, env), msg, hashlib.sha256).hexdigest()


def address_tag(address: str, env: dict | None = None) -> str:
    """Keyed hash of the address alone. Suppression rows hold this, so the same address under another ref still matches."""
    address = address.strip().lower()
    return hmac.new(key_for(address, env), b"address:" + address.encode("utf-8"), hashlib.sha256).hexdigest()


def canonical_mailbox(address: str) -> str:
    """The mailbox identity that suppression matches on, so an alias cannot dodge it. Over-matching is the safe error.

      * lower case, trimmed
      * a `+tag` suffix on the local part is dropped (jo+news@x.com is jo@x.com)
      * gmail.com and googlemail.com: dots in the local part are ignored and the domain is gmail.com
    Other aliasing a provider allows (custom domains, catch-all, forwarding) is invisible here: a person adds the
    other address to the suppression list by reference, and the same canonical form then covers its plus-aliases.
    """
    a = address.strip().lower()
    local, _, domain = a.rpartition("@")
    if not local:
        return a
    local = local.split("+", 1)[0]
    if domain in ("gmail.com", "googlemail.com"):
        local, domain = local.replace(".", ""), "gmail.com"
    return f"{local}@{domain}"


def canonical_tag(address: str, env: dict | None = None) -> str:
    """Keyed hash of the canonical mailbox. The key choice still follows the address as given."""
    k = key_for(address.strip().lower(), env)
    return hmac.new(k, b"mailbox:" + canonical_mailbox(address).encode("utf-8"), hashlib.sha256).hexdigest()


def same(a: str, b: str) -> bool:
    return hmac.compare_digest(a.encode(), b.encode())
