"""Small HTTP MCP probe for this local read-only pilot. No secret or raw-result logging.

OAuth refresh for the scoped Executor connection:
- one refresh at a time across processes (private flock), with the bundle re-read under the lock;
- the access token must outlive one model run (210 s) plus a startup margin;
- the resource and token endpoint are fixed loopback URLs; HTTP redirects are refused;
- a rotated bundle is saved to Vault with retry and read-back verification, falling back to a
  Vault recovery entry that the next call promotes. A Vault outage that defeats both, or process
  death between the token response and the save, still loses the rotated refresh token.
"""
import contextlib
import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import urllib.error
import urllib.request
from urllib.parse import urlencode

from readonly_relay import decode_messages, match_response

ROOT = Path(__file__).resolve().parent.parent
VAULT = "/Users/zero-suminc./bin/zsvault"
ORIGIN = "http://localhost:4400"
RESOURCE = ORIGIN + "/mcp?connection=executor-readonly-pilot"
TOKEN_URL = ORIGIN + "/api/auth/oauth2/token"
ENTRY = "executor_local_pilot_oauth"
RECOVERY_ENTRY = ENTRY + "_recovery"
LOCK = ROOT / ".tmp" / "oauth-refresh.lock"
LOCK_TIMEOUT = 120
MODEL_RUN_SECONDS = 210
STARTUP_MARGIN = 60
MIN_LIFETIME = MODEL_RUN_SECONDS + STARTUP_MARGIN
SAVE_ATTEMPTS = 3
SAVE_BACKOFF = 0.5


class VaultPersistError(RuntimeError):
    pass


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def open_url(request, timeout):
    """Open without following redirects, so a bearer token never leaves the fixed URL."""
    try:
        return OPENER.open(request, timeout=timeout)
    except urllib.error.HTTPError as error:
        error.close()
        if 300 <= error.code < 400:
            raise RuntimeError(f"Refused HTTP redirect ({error.code})") from None
        raise RuntimeError(f"HTTP failure ({error.code})") from None


def vault(entry):
    result = subprocess.run([VAULT, "get", entry], capture_output=True, text=True, check=True)
    return result.stdout.strip()


def _vault_try_get(entry):
    result = subprocess.run([VAULT, "get", entry], capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 and result.stdout.strip() else None


def _vault_put(entry, text):
    for command in ("edit", "add"):
        argv = [VAULT, command, entry]
        if command == "add":
            argv += ["--type", "api_key"]
        argv += ["--yes", "--value-stdin"]
        if subprocess.run(argv, input=text, capture_output=True, text=True).returncode == 0:
            return True
        if entry == ENTRY:  # the canonical entry is never re-created
            return False
    return False


def _save_verified(entry, bundle):
    text = json.dumps(bundle, sort_keys=True)
    for attempt in range(SAVE_ATTEMPTS):
        if _vault_put(entry, text):
            stored = _vault_try_get(entry)
            try:
                if stored is not None and json.loads(stored) == bundle:
                    return True
            except json.JSONDecodeError:
                pass
        if attempt + 1 < SAVE_ATTEMPTS:
            time.sleep(SAVE_BACKOFF * 2 ** attempt)
    return False


def _remove_recovery():
    subprocess.run([VAULT, "rm", RECOVERY_ENTRY, "--yes"], capture_output=True, text=True)


def _remaining(bundle):
    return bundle["obtained_at"] / 1000 + bundle["expires_in"] - time.time()


def _check(bundle):
    if bundle.get("resource") != RESOURCE:
        raise RuntimeError("OAuth bundle resource is not the fixed scoped Executor URL")
    for key in ("client_id", "refresh_token", "access_token"):
        if not isinstance(bundle.get(key), str) or not bundle[key]:
            raise RuntimeError(f"OAuth bundle lacks {key}")
    for key in ("expires_in", "obtained_at"):
        if type(bundle.get(key)) not in (int, float) or bundle[key] <= 0:
            raise RuntimeError(f"OAuth bundle has invalid {key}")
    if str(bundle.get("token_type", "bearer")).lower() != "bearer":
        raise RuntimeError("OAuth bundle token type is not bearer")
    return bundle


def _load():
    canonical = _check(json.loads(vault(ENTRY)))
    text = _vault_try_get(RECOVERY_ENTRY)
    if text is None:
        return canonical
    recovery = _check(json.loads(text))
    if recovery["obtained_at"] > canonical["obtained_at"]:
        if not _save_verified(ENTRY, recovery):
            print("Executor OAuth: recovery entry kept; canonical Vault entry still not writable",
                  file=sys.stderr)
            return recovery
        canonical = recovery
    _remove_recovery()
    return canonical


@contextlib.contextmanager
def _refresh_lock():
    LOCK.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    fd = os.open(LOCK, os.O_RDWR | os.O_CREAT, 0o600)
    try:
        deadline = time.monotonic() + LOCK_TIMEOUT
        while True:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() > deadline:
                    raise RuntimeError("Timed out waiting for the OAuth refresh lock") from None
                time.sleep(0.05)
        yield
    finally:
        os.close(fd)


def _refresh(bundle):
    started_ms = int(time.time() * 1000)
    request = urllib.request.Request(
        TOKEN_URL,
        urlencode({"grant_type": "refresh_token", "client_id": bundle["client_id"],
                   "refresh_token": bundle["refresh_token"], "resource": bundle["resource"]}).encode(),
        {"Content-Type": "application/x-www-form-urlencoded"},
    )
    with open_url(request, 30) as response:
        updated = json.load(response)
    if not isinstance(updated, dict) or not updated.get("access_token"):
        raise RuntimeError("Executor OAuth refresh returned no access token")
    # Clock starts before the request, so the computed lifetime never overstates.
    return {**bundle, **updated, "resource": bundle["resource"], "obtained_at": started_ms}


def oauth(force_refresh=False, min_lifetime=MIN_LIFETIME):
    """Return a bundle whose access token stays valid for at least min_lifetime seconds."""
    with _refresh_lock():
        bundle = _load()
        if not force_refresh and _remaining(bundle) >= min_lifetime:
            return bundle
        fresh = _check(_refresh(bundle))
        if not _save_verified(ENTRY, fresh):
            if not _save_verified(RECOVERY_ENTRY, fresh):
                raise VaultPersistError("Refreshed OAuth tokens could not be saved to Vault; "
                                        "the scoped connection may need reauthorization")
            print("Executor OAuth: canonical Vault save failed; tokens kept in recovery entry "
                  f"{RECOVERY_ENTRY}, promoted on next use", file=sys.stderr)
        if _remaining(fresh) < min_lifetime:
            raise RuntimeError(f"Executor access-token lifetime is below {min_lifetime} s")
        return fresh


class MCP:
    def __init__(self, url, headers=None, initialize=True):
        self.url = url
        self.headers = {"Content-Type": "application/json",
                        "Accept": "application/json, text/event-stream", **(headers or {})}
        self.sequence = 0
        if initialize:
            init = self.rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {},
                            "clientInfo": {"name": "ZeroSum read-only pilot", "version": "1"}})
            if not isinstance(init, dict) or not isinstance(init.get("protocolVersion"), str):
                raise RuntimeError("MCP initialize returned no protocol version")
            self.rpc("notifications/initialized", {}, notification=True)

    def rpc(self, method, params, notification=False):
        self.sequence += 1
        payload = {"jsonrpc": "2.0", "method": method, "params": params}
        if not notification:
            payload["id"] = self.sequence
        req = urllib.request.Request(self.url, json.dumps(payload).encode(), self.headers)
        with open_url(req, 120) as response:
            session = response.headers.get("mcp-session-id")
            if session:
                self.headers["Mcp-Session-Id"] = session
            content_type = response.headers.get("Content-Type", "")
            raw = response.read().decode()
        if not raw:
            return None
        if notification:
            return None
        result = match_response(decode_messages(raw, content_type), self.sequence)
        if result is None:
            raise RuntimeError("No matching MCP response")
        if "error" in result:
            raise RuntimeError("MCP protocol failure: " + str(result["error"].get("code")))
        return result.get("result")

    def call(self, name, arguments):
        return self.rpc("tools/call", {"name": name, "arguments": arguments})


def executor():
    return MCP(RESOURCE, {"Authorization": "Bearer " + oauth()["access_token"]})


def sources():
    token = os.environ.get("ZS_MEMORY_TOKEN_CODEX") or vault("zs_memory_token_codex")
    return (
        MCP("http://127.0.0.1:11461/mcp"),
        MCP("http://127.0.0.1:8765/mcp", {"Authorization": "Bearer " + token,
                                               "X-Client-Name": "codex"}),
    )


def unwrap(result):
    if result.get("isError"):
        raise RuntimeError("Upstream MCP tool returned isError")
    if "structuredContent" in result:
        return result["structuredContent"]
    texts = [x["text"] for x in result.get("content", []) if x.get("type") == "text"]
    if len(texts) == 1:
        try:
            return json.loads(texts[0])
        except json.JSONDecodeError:
            return texts[0]
    return texts
