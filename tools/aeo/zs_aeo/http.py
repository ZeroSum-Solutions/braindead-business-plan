"""Small HTTP fetcher with an injectable interface so audits can run against fixtures in tests."""
import urllib.error
import urllib.request
from dataclasses import dataclass, field


@dataclass
class Resp:
    status: int
    body: str = ""
    headers: dict = field(default_factory=dict)


class Fetcher:
    def __init__(self, timeout: int = 30):
        self.timeout = timeout

    def get(self, url: str, ua: str = "Mozilla/5.0 (compatible; zs-aeo/0.1)", accept: str = "*/*") -> Resp:
        req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept": accept})
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                return Resp(r.status, r.read(3_000_000).decode("utf-8", "replace"), {k.lower(): v for k, v in r.headers.items()})
        except urllib.error.HTTPError as e:
            return Resp(e.code, "", {k.lower(): v for k, v in (e.headers or {}).items()})
        except Exception as e:  # network error: status 0 keeps the audit going
            return Resp(0, "", {"error": str(e)[:200]})
