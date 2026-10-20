"""HTTP client for the Trader API (stdlib only). Used by the Lab: lab-sync, the CLI and the panel."""
from __future__ import annotations

import gzip
import json
import socket
import urllib.error
import urllib.request
from datetime import datetime
from urllib.parse import urlencode


class TraderUnreachable(RuntimeError):
    """No answer at all (offline, wrong URL, timeout)."""


class TraderError(RuntimeError):
    def __init__(self, status: int, detail):
        super().__init__(f"HTTP {status}: {detail}")
        self.status, self.detail = status, detail


class TraderClient:
    def __init__(self, url: str, token: str, timeout: float = 15.0):
        self.url = url.rstrip("/")
        self.token = token
        self.timeout = timeout

    def _call(self, method: str, path: str, body=None, timeout: float | None = None) -> tuple[bytes, dict]:
        data = None if body is None else json.dumps(body).encode()
        req = urllib.request.Request(self.url + path, data=data, method=method, headers={
            "Authorization": f"Bearer {self.token}", "Accept-Encoding": "gzip",
            **({"Content-Type": "application/json"} if data is not None else {})})
        try:
            with urllib.request.urlopen(req, timeout=timeout or self.timeout) as r:
                raw, headers = r.read(), {k.lower(): v for k, v in r.headers.items()}
        except urllib.error.HTTPError as e:
            raw = e.read()
            if e.headers.get("Content-Encoding") == "gzip":
                raw = gzip.decompress(raw)
            try:
                detail = json.loads(raw)
            except ValueError:
                detail = raw.decode(errors="replace")[:300]
            raise TraderError(e.code, detail.get("detail", detail) if isinstance(detail, dict) else detail) from None
        except (urllib.error.URLError, socket.timeout, TimeoutError, ConnectionError, OSError) as e:
            raise TraderUnreachable(f"{self.url}: {getattr(e, 'reason', e)}") from None
        if headers.get("content-encoding") == "gzip":
            raw = gzip.decompress(raw)
        return raw, headers

    def _json(self, method: str, path: str, body=None, timeout: float | None = None):
        raw, _ = self._call(method, path, body, timeout)
        return json.loads(raw) if raw else None

    def status(self) -> dict:
        return self._json("GET", "/status")

    def symbols(self) -> list[str]:
        return self._json("GET", "/symbols", timeout=60)

    def export(self, after: int) -> tuple[list[dict], dict]:
        raw, h = self._call("GET", f"/export?after={after}", timeout=120)
        rows = [json.loads(line) for line in raw.decode().splitlines() if line.strip()]
        return rows, {"store_id": h.get("x-store-id"), "acked_upto": int(h.get("x-acked-upto", 0)),
                      "last_seq": int(h.get("x-last-seq", after)), "more": h.get("x-more") == "1"}

    def ack(self, store_id: str, upto: int, count: int, sha256: str) -> dict:
        return self._json("POST", "/ack", {"store_id": store_id, "upto": upto, "count": count, "sha256": sha256})

    def put_bundle(self, bundle: dict) -> dict:
        return self._json("PUT", "/bundle", bundle, timeout=60)

    def standby(self, reason: str) -> dict:
        return self._json("POST", "/standby", {"reason": reason})

    def resume(self, reason: str) -> dict:
        return self._json("POST", "/resume", {"reason": reason})

    def deals(self, position_id: str) -> list[dict]:
        """A position's deals at the broker (read-only; `trader repair-trades`)."""
        return self._json("GET", f"/deals?{urlencode({'position_id': position_id})}", timeout=60)

    def symbols(self) -> list[str]:
        """The broker's own symbol names, through the Trader (read-only)."""
        return self._json("GET", "/symbols", timeout=60)

    def bars(self, symbol: str, tf: str, start: datetime, end: datetime) -> list[list]:
        q = urlencode({"symbol": symbol, "tf": tf, "start": start.isoformat(), "end": end.isoformat()})
        return self._json("GET", f"/bars?{q}", timeout=180)
