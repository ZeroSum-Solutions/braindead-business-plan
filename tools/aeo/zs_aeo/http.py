"""Small HTTP fetcher with an injectable interface so audits can run against fixtures in tests.

The real Fetcher refuses non-http(s) URLs and hosts that resolve to loopback, private, link-local or
reserved addresses, on the first request and on every redirect hop, because an audited site controls
sitemap and redirect targets (SSRF). Pass allow_private=True only to audit a local dev server.
"""
import ipaddress
import socket
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from urllib.parse import urlsplit


@dataclass
class Resp:
    status: int
    body: str = ""
    headers: dict = field(default_factory=dict)


def url_allowed(url: str, allow_private: bool = False) -> bool:
    u = urlsplit(url)
    if u.scheme not in ("http", "https") or not u.hostname:
        return False
    if allow_private:
        return True
    try:
        infos = socket.getaddrinfo(u.hostname, u.port or (443 if u.scheme == "https" else 80), type=socket.SOCK_STREAM)
    except OSError:
        return False
    for info in infos:
        ip = ipaddress.ip_address(info[4][0].split("%")[0])
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_multicast or ip.is_unspecified:
            return False
    return True


class _Guard(urllib.request.HTTPRedirectHandler):
    def __init__(self, allow_private):
        self.allow_private = allow_private

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not url_allowed(newurl, self.allow_private):
            raise urllib.error.URLError("redirect to a blocked address: " + newurl[:120])
        return super().redirect_request(req, fp, code, msg, headers, newurl)


class Fetcher:
    def __init__(self, timeout: int = 30, allow_private: bool = False):
        self.timeout = timeout
        self.allow_private = allow_private
        self._opener = urllib.request.build_opener(_Guard(allow_private))

    def get(self, url: str, ua: str = "Mozilla/5.0 (compatible; zs-aeo/0.1)", accept: str = "*/*") -> Resp:
        if not url_allowed(url, self.allow_private):
            return Resp(0, "", {"error": "blocked address or scheme"})
        req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept": accept})
        try:
            with self._opener.open(req, timeout=self.timeout) as r:
                return Resp(r.status, r.read(3_000_000).decode("utf-8", "replace"), {k.lower(): v for k, v in r.headers.items()})
        except urllib.error.HTTPError as e:
            return Resp(e.code, "", {k.lower(): v for k, v in (e.headers or {}).items()})
        except Exception as e:  # network error: status 0 keeps the audit going
            return Resp(0, "", {"error": str(e)[:200]})
