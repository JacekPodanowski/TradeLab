"""The PC's panel reading the VPS Lab (LAB_URL set; docs/VPS.md, phase 3): a client of the `lab-api` (labapi.py).

`LabClient.call(name, ...)` runs a lab_pages.CALLS function on the VPS; `RemoteSource` is the panel's data source
with every method answered by the VPS's AnalyzerSource. The panel's pages don't know the difference: the same
errors are raised, and a VPS that can't be reached is "data unavailable" (the page says so, the top bar goes grey).
"""
from __future__ import annotations

import urllib.error
import urllib.request
from datetime import datetime, timezone

from .. import labrpc
from ..labapi import SOURCE_METHODS
from .api import DataUnavailable


class LabUnreachable(DataUnavailable):
    """The lab-api didn't answer (VPS down, Tailscale off, wrong URL or token)."""


class LabClient:
    def __init__(self, url: str, token: str, timeout: float = 20.0, transport=None):
        self.url, self.token, self.timeout = url.rstrip("/"), token, timeout
        self._transport = transport or self._http

    def _http(self, path: str, body: bytes, headers: dict) -> tuple[int, bytes]:
        req = urllib.request.Request(f"{self.url}{path}", data=body, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            return e.code, e.read()
        except (urllib.error.URLError, OSError) as e:
            raise LabUnreachable(f"the VPS Lab is not reachable at {self.url}: {getattr(e, 'reason', e)}") from None

    def _post(self, path: str, args, kwargs):
        headers = {"Content-Type": "application/json", labrpc.TOKEN_HEADER: f"Bearer {self.token}"}
        status, body = self._transport(path, labrpc.dumps({"args": list(args), "kwargs": kwargs}).encode(), headers)
        try:
            doc = labrpc.loads(body)
        except ValueError:
            doc = {}
        if status == 200:
            return doc["result"]
        if status == 401:
            raise LabUnreachable("the lab-api refused the token (LAB_TOKEN differs from the VPS's)")
        if doc.get("error"):
            raise labrpc.error_classes().get(doc["error"], RuntimeError)(doc.get("detail", doc["error"]))
        raise LabUnreachable(f"the lab-api answered {status}: {doc.get('detail') or body[:100]!r}")

    def call(self, name: str, *args, **kwargs):
        return self._post(f"/v1/call/{name}", args, kwargs)

    def source(self, method: str, *args, **kwargs):
        return self._post(f"/v1/source/{method}", args, kwargs)


class RemoteSource:
    """dashboard/api.py's AnalyzerSource, answered by the VPS."""

    sample = False

    def __init__(self, client: LabClient):
        self._client = client

    def now(self) -> datetime:
        return datetime.now(timezone.utc)

    def __getattr__(self, name: str):
        if name not in SOURCE_METHODS:
            raise AttributeError(name)
        return lambda *a, **k: self._client.source(name, *a, **k)

    def traded_versions(self, backtests: dict | None = None) -> dict:
        return {fam: set(vs) for fam, vs in self._client.source("traded_versions", backtests).items()}
