"""Small HTTP fetcher with an injectable interface so audits can run against fixtures in tests.

SSRF guard (an audited site controls sitemap and redirect targets):
- only http and https, a valid host and a valid port;
- every address the host resolves to must be global (no loopback, private, link-local, CGNAT
  100.64/10, reserved, multicast, unspecified, or IPv4-mapped forms of those);
- the connection goes to the address that was checked (pinned IP, TLS SNI and Host header keep the
  name), so a DNS answer that changes between check and connect cannot reach a private address;
- redirects are followed by hand, at most MAX_REDIRECTS, and every hop is checked again;
- environment proxies are ignored;
- every request has an overall deadline (`Fetcher.deadline`, default 60 s) on top of the per-read socket
  timeout, so a server that trickles headers or a body cannot stall the audit, and a body is read
  in chunks and cut at MAX_BYTES.
`allow_private_origin` ("http://localhost:3000") lets exactly that scheme, host and port through, for
auditing a local dev server. Every other private target stays blocked.
"""
import codecs
import http.client
import ipaddress
import re
import socket
import ssl
import threading
import time
from dataclasses import dataclass, field
from urllib.parse import urljoin, urlsplit

MAX_BYTES = 3_000_000
MAX_REDIRECTS = 5
CHUNK = 65_536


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
        self.live_sock = None  # kept after http.client detaches self.sock from a will-close response

    def connect(self):
        self.sock = self.live_sock = socket.create_connection((self._ip, self.port), self.timeout)


class _PinnedHTTPS(http.client.HTTPSConnection):
    def __init__(self, host, ip, port, timeout):
        super().__init__(host, port, timeout=timeout, context=ssl.create_default_context())
        self._ip = ip
        self.live_sock = None

    def connect(self):
        sock = socket.create_connection((self._ip, self.port), self.timeout)
        self.sock = self.live_sock = self._context.wrap_socket(sock, server_hostname=self.host)


def same_site(start: str, target: str) -> bool:
    """True when `target` has exactly the origin of `start` (scheme, host, port; trailing dot ignored). The consent
    covers the origin the person named; a www/apex or http/https redirect is another origin and stops the probe."""
    a, b = _origin(start), _origin(target)
    return bool(a) and a == b


MAX_INTERVAL = 3600.0  # seconds; the longest wait a fetcher will pace


def pace_key(host: str) -> str:
    """One pacing key per site: lowercase IDNA (Punycode) name, trailing dot and a leading `www.` removed, so
    apex, www and Unicode spellings of one site share one Crawl-delay."""
    h = (host or "").strip().lower()
    try:
        h = h.encode("idna").decode("ascii")  # also maps the Unicode full stops (。．｡) to "."
    except UnicodeError:
        pass
    h = h.rstrip(".")
    return h[4:] if h.startswith("www.") else h


def check_interval(v, name="interval") -> float:
    """A wait must be a finite number of seconds from 0 to MAX_INTERVAL."""
    v = float(v)
    if not (0 <= v <= MAX_INTERVAL):  # also false for NaN and inf
        raise ValueError(f"{name} must be a number of seconds from 0 to {MAX_INTERVAL:g}")
    return v + 0.0  # -0.0 -> 0.0


_CHARSET = re.compile(rb"charset\s*=\s*[\"']?([A-Za-z0-9_.:-]{1,40})", re.I)


ALLOWED_CODECS = {"utf-8", "ascii", "shift_jis", "euc_jp", "euc_kr", "gb18030", "gbk", "gb2312", "big5", "koi8-r", "koi8-u"} \
    | {f"cp125{i}" for i in range(9)} | {f"iso8859-{i}" for i in range(1, 17)}  # windows-125x, iso-8859-x


def decode_body(raw: bytes, headers: dict) -> str:
    """Decode with the charset the Content-Type header declares, else the HTML meta charset, else UTF-8.
    Only ALLOWED_CODECS are used; any other name falls back to UTF-8."""
    m = re.search(r"charset\s*=\s*[\"']?([A-Za-z0-9_.:-]{1,40})", headers.get("content-type", ""), re.I)
    name = m.group(1) if m else None
    if name is None:
        m2 = _CHARSET.search(raw[:2048])
        name = m2.group(1).decode("ascii", "ignore") if m2 else None
    if name:
        try:
            if codecs.lookup(name).name in ALLOWED_CODECS:
                return raw.decode(name, "replace")
        except (LookupError, ValueError):
            pass
    return raw.decode("utf-8", "replace")


class Fetcher:
    def __init__(self, timeout: int = 30, allow_private_origin: str = None, deadline: float = 60.0,
                 min_interval: float = 0.5, clock=time.monotonic, sleep=time.sleep):
        self.timeout = timeout
        self.allow_private_origin = allow_private_origin
        self.deadline = deadline  # seconds for one request (each redirect hop gets its own)
        # Default seconds between two requests to one site (pace_key). One audit at a time per Fetcher: the audit
        # sets host_interval {pace_key: seconds} from the site's Crawl-delay; other sites keep the default.
        self.min_interval = check_interval(min_interval, "min_interval")
        self.host_interval = {}
        self._clock, self._sleep = clock, sleep
        self._last = {}
        self._locks = {}
        self._locks_guard = threading.Lock()

    def _host_lock(self, host):
        with self._locks_guard:
            return self._locks.setdefault(host, threading.Lock())

    def _pace(self, key):
        """Wait until the site's interval has passed since its last request ended (the clock is read again after
        each sleep, so an oversleep never shortens the gap). Call with the site's lock held."""
        if key not in self._last:
            return
        interval = self.host_interval.get(key, self.min_interval)
        while True:
            wait = self._last[key] + interval - self._clock()
            if wait <= 0:
                break
            self._sleep(wait)

    def _once(self, url, origin, ip, headers):
        scheme, host, port = origin
        cls = _PinnedHTTPS if scheme == "https" else _PinnedHTTP
        conn = cls(host, ip, port, self.timeout)
        u = urlsplit(url)
        path = (u.path or "/") + ("?" + u.query if u.query else "")
        end = time.monotonic() + self.deadline

        def expire():  # wakes a blocked recv: a slow header or body trickle cannot outlive the deadline
            sock = conn.live_sock
            if sock is not None:
                try:
                    sock.shutdown(socket.SHUT_RDWR)
                except OSError:
                    pass
                try:
                    sock.close()
                except OSError:
                    pass

        timer = threading.Timer(self.deadline, expire)
        timer.daemon = True
        timer.start()
        try:
            conn.request("GET", path, headers=headers)
            r = conn.getresponse()
            chunks, got = [], 0
            while got < MAX_BYTES:
                if time.monotonic() >= end:
                    raise TimeoutError("request deadline exceeded")
                part = r.read(min(CHUNK, MAX_BYTES - got))
                if not part:
                    break
                chunks.append(part)
                got += len(part)
            return r.status, b"".join(chunks), {k.lower(): v for k, v in r.getheaders()}
        finally:
            timer.cancel()
            conn.close()

    def get_same_site(self, url: str, ua: str) -> Resp:
        """Like get, but a redirect off the exact origin (scheme, host, port) is not followed: the consented bot
        probe sends spoofed bot user agents only to the origin the person named."""
        return self.get(url, ua, stay_on_site=True)

    def get(self, url: str, ua: str = "Mozilla/5.0 (compatible; zs-aeo/0.2)", accept: str = "*/*",
            stay_on_site: bool = False, follow: bool = True) -> Resp:
        """follow=False returns a redirect answer as it is (status, Location header, requested url) so the caller
        can judge each hop itself."""
        start = url
        headers = {"User-Agent": ua, "Accept": accept, "Accept-Encoding": "identity"}
        hops = []
        for _ in range(MAX_REDIRECTS + 1):
            ok = resolve(url, self.allow_private_origin)
            if not ok:
                return Resp(0, "", {"error": "blocked address, scheme or port"})
            key = pace_key(ok[0][1])
            with self._host_lock(key):  # one request at a time per site; other sites are not held up
                self._pace(key)
                try:
                    status, raw, hdrs = self._once(url, ok[0], ok[1], headers)
                except Exception as e:  # network error: status 0 keeps the audit going
                    return Resp(0, "", {"error": type(e).__name__})
                finally:
                    self._last[key] = self._clock()  # the gap runs from the end of this request
            if status in (301, 302, 303, 307, 308) and hdrs.get("location"):
                if not follow:
                    return Resp(status, "", hdrs, 0, url, hops)
                try:
                    url = urljoin(url, hdrs["location"])
                except ValueError:  # a Location such as "http://[bad" is not a URL
                    return Resp(0, "", {"error": "bad redirect target"}, 0, url, hops)
                hops.append((status, url))
                if stay_on_site and not same_site(start, url):
                    return Resp(0, "", {"error": "redirect to another site not followed"}, 0, url, hops)
                continue
            body = decode_body(raw, hdrs) if status < 400 else ""
            return Resp(status, body, hdrs, len(raw) if status < 400 else 0, url, hops)
        return Resp(0, "", {"error": "too many redirects"}, 0, url, hops)
