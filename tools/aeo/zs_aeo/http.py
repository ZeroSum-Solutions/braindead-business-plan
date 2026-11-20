"""Small HTTP fetcher with an injectable interface so audits can run against fixtures in tests.

SSRF guard (an audited site controls sitemap and redirect targets):
- only http and https, a valid host and a valid port;
- every address the host resolves to must be global (no loopback, private, link-local, CGNAT
  100.64/10, reserved, multicast, unspecified, or IPv4-mapped forms of those);
- the connection goes to the address that was checked (pinned IP, TLS SNI and Host header keep the
  name), so a DNS answer that changes between check and connect cannot reach a private address;
- redirects are followed by hand, at most MAX_REDIRECTS, and every hop is checked again;
- environment proxies are ignored.
`allow_private_origin` ("http://localhost:3000") lets exactly that scheme, host and port through, for
auditing a local dev server. Every other private target stays blocked.
"""
import http.client
import ipaddress
import socket
import ssl
from dataclasses import dataclass, field
from urllib.parse import urljoin, urlsplit

MAX_BYTES = 3_000_000
MAX_REDIRECTS = 5


@dataclass
class Resp:
    status: int
    body: str = ""
    headers: dict = field(default_factory=dict)
    nbytes: int = 0  # bytes read from the wire (before decoding)
    url: str = ""  # final URL after redirects ("" = the requested URL)
    redirects: list = field(default_factory=list)  # [(status, location)] per hop


def _origin(url: str):
    """(scheme, host, port) or None when the URL is not http(s) or the port is invalid."""
    try:
        u = urlsplit(url)
        port = u.port  # raises ValueError on a bad port
    except ValueError:
        return None
    if u.scheme not in ("http", "https") or not u.hostname:
        return None
    return u.scheme, u.hostname.lower().rstrip("."), port or (443 if u.scheme == "https" else 80)


def ip_is_public(ip: str) -> bool:
    try:
        a = ipaddress.ip_address(ip.split("%")[0])
    except ValueError:
        return False
    if getattr(a, "ipv4_mapped", None):
        a = a.ipv4_mapped
    return a.is_global and not a.is_multicast


def resolve(url: str, allow_private_origin: str = None):
    """Return (origin, ip) for a URL that passes the guard, or None."""
    o = _origin(url)
    if not o:
        return None
    try:
        infos = socket.getaddrinfo(o[1], o[2], type=socket.SOCK_STREAM)
    except (OSError, UnicodeError, ValueError):
        return None
    ips = [i[4][0] for i in infos]
    if not ips:
        return None
    if allow_private_origin and _origin(allow_private_origin) == o:
        return o, ips[0]
    if not all(ip_is_public(ip) for ip in ips):
        return None
    return o, ips[0]


def url_allowed(url: str, allow_private_origin: str = None) -> bool:
    return resolve(url, allow_private_origin) is not None


class _PinnedHTTP(http.client.HTTPConnection):
    def __init__(self, host, ip, port, timeout):
        super().__init__(host, port, timeout=timeout)
        self._ip = ip

    def connect(self):
        self.sock = socket.create_connection((self._ip, self.port), self.timeout)


class _PinnedHTTPS(http.client.HTTPSConnection):
    def __init__(self, host, ip, port, timeout):
        super().__init__(host, port, timeout=timeout, context=ssl.create_default_context())
        self._ip = ip

    def connect(self):
        sock = socket.create_connection((self._ip, self.port), self.timeout)
        self.sock = self._context.wrap_socket(sock, server_hostname=self.host)


class Fetcher:
    def __init__(self, timeout: int = 30, allow_private_origin: str = None):
        self.timeout = timeout
        self.allow_private_origin = allow_private_origin

    def _once(self, url, origin, ip, headers):
        scheme, host, port = origin
        cls = _PinnedHTTPS if scheme == "https" else _PinnedHTTP
        conn = cls(host, ip, port, self.timeout)
        u = urlsplit(url)
        path = (u.path or "/") + ("?" + u.query if u.query else "")
        try:
            conn.request("GET", path, headers=headers)
            r = conn.getresponse()
            raw = r.read(MAX_BYTES)
            return r.status, raw, {k.lower(): v for k, v in r.getheaders()}
        finally:
            conn.close()

    def get(self, url: str, ua: str = "Mozilla/5.0 (compatible; zs-aeo/0.2)", accept: str = "*/*") -> Resp:
        headers = {"User-Agent": ua, "Accept": accept, "Accept-Encoding": "identity"}
        hops = []
        for _ in range(MAX_REDIRECTS + 1):
            ok = resolve(url, self.allow_private_origin)
            if not ok:
                return Resp(0, "", {"error": "blocked address, scheme or port"})
            try:
                status, raw, hdrs = self._once(url, ok[0], ok[1], headers)
            except Exception as e:  # network error: status 0 keeps the audit going
                return Resp(0, "", {"error": type(e).__name__})
            if status in (301, 302, 303, 307, 308) and hdrs.get("location"):
                url = urljoin(url, hdrs["location"])
                hops.append((status, url))
                continue
            body = raw.decode("utf-8", "replace") if status < 400 else ""
            return Resp(status, body, hdrs, len(raw) if status < 400 else 0, url, hops)
        return Resp(0, "", {"error": "too many redirects"}, 0, url, hops)
