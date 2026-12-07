"""A tiny local HTTP proxy that lets a headless browser reach public addresses only.

Every request a rendered page makes (CONNECT for https, absolute-URI GET for http) is resolved here; the connection is
made only if every address of the host is public (zs_aeo.http.ip_is_public), and it goes to the address that was
checked. Loopback, private, link-local and metadata addresses are refused, so a page can't use the browser to reach
this machine or its network. Runs in a background thread for the length of a `with` block.

The same proxy guards the fix engine's preview browser (tools/fix-engine/zs_fix/proxy.py); keep the two in step.
"""
import asyncio
import socket
import threading

from zs_aeo.http import ip_is_public

ALLOWED_PORTS = {80, 443}


def check(host, port):
    """The public IP to connect to, or None."""
    if port not in ALLOWED_PORTS or not host:
        return None
    try:
        ips = [i[4][0] for i in socket.getaddrinfo(host.strip("[]"), port, type=socket.SOCK_STREAM)]
    except (OSError, UnicodeError):
        return None
    return ips[0] if ips and all(ip_is_public(ip) for ip in ips) else None


async def _pipe(r, w):
    try:
        while True:
            data = await r.read(65536)
            if not data:
                break
            w.write(data)
            await w.drain()
    except (ConnectionError, asyncio.CancelledError, OSError):
        pass
    finally:
        try:
            w.close()
        except Exception:
            pass


async def _handle(reader, writer):
    try:
        head = await asyncio.wait_for(reader.readuntil(b"\r\n\r\n"), 15)
    except (asyncio.IncompleteReadError, asyncio.LimitOverrunError, asyncio.TimeoutError, ConnectionError):
        writer.close()
        return
    line = head.split(b"\r\n", 1)[0].decode("latin-1")
    parts = line.split(" ")
    if len(parts) != 3:
        writer.close()
        return
    method, target, ver = parts
    if method == "CONNECT":
        host, _, port = target.rpartition(":")
        port = int(port) if port.isdigit() else 0
        rest = b""
    elif target.startswith("http://"):
        hostport = target[7:].split("/", 1)[0]
        host, _, port = hostport.partition(":")
        port = int(port) if port.isdigit() else 80
        path = "/" + target[7:].split("/", 1)[1] if "/" in target[7:] else "/"
        rest = f"{method} {path} {ver}\r\n".encode("latin-1") + head.split(b"\r\n", 1)[1]
    else:
        writer.write(b"HTTP/1.1 400 Bad Request\r\n\r\n")
        writer.close()
        return
    ip = await asyncio.get_running_loop().run_in_executor(None, check, host, port)
    if not ip:
        writer.write(b"HTTP/1.1 403 Forbidden\r\nContent-Length: 0\r\n\r\n")
        await writer.drain()
        writer.close()
        return
    try:
        ur, uw = await asyncio.wait_for(asyncio.open_connection(ip, port), 15)
    except (OSError, asyncio.TimeoutError):
        writer.write(b"HTTP/1.1 502 Bad Gateway\r\nContent-Length: 0\r\n\r\n")
        writer.close()
        return
    if method == "CONNECT":
        writer.write(b"HTTP/1.1 200 Connection Established\r\n\r\n")
        await writer.drain()
    else:
        uw.write(rest)
        await uw.drain()
    await asyncio.gather(_pipe(reader, uw), _pipe(ur, writer))


class PublicOnlyProxy:
    def __enter__(self):
        self.loop = asyncio.new_event_loop()
        ready = threading.Event()

        def run():
            asyncio.set_event_loop(self.loop)
            self.server = self.loop.run_until_complete(asyncio.start_server(_handle, "127.0.0.1", 0))
            self.port = self.server.sockets[0].getsockname()[1]
            ready.set()
            self.loop.run_forever()
        self.thread = threading.Thread(target=run, daemon=True)
        self.thread.start()
        ready.wait(10)
        return self

    def __exit__(self, *exc):
        self.loop.call_soon_threadsafe(self.loop.stop)
        self.thread.join(5)
