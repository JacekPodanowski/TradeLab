"""The wire format between the PC's panel and the VPS `lab-api` (docs/VPS.md, phase 3): JSON that keeps datetimes,
dates and sets, and a name for each error the panel handles, so the client raises the same error the local code would.
"""
from __future__ import annotations

import json
from datetime import date, datetime
from pathlib import Path

TOKEN_HEADER = "authorization"        # "Bearer <LAB_TOKEN>": one token for every service on the private link (docs/VPS.md)


def _default(o):
    if isinstance(o, datetime):
        return {"__dt__": o.isoformat()}
    if isinstance(o, date):
        return {"__date__": o.isoformat()}
    if isinstance(o, (set, frozenset)):
        return {"__set__": sorted(o, key=str)}
    if isinstance(o, Path):
        return str(o)
    raise TypeError(f"{type(o).__name__} is not JSON serialisable")


def _hook(d: dict):
    if len(d) == 1:
        if "__dt__" in d:
            return datetime.fromisoformat(d["__dt__"])
        if "__date__" in d:
            return date.fromisoformat(d["__date__"])
        if "__set__" in d:
            return set(d["__set__"])
    return d


def dumps(obj) -> str:
    return json.dumps(obj, default=_default, ensure_ascii=False)


def loads(text: str | bytes):
    return json.loads(text, object_hook=_hook)


def error_classes() -> dict[str, type]:
    """The errors a panel call may raise on the Lab, by name (imported late: the panel's modules import this one)."""
    from .dashboard.api import DataUnavailable, NotFound
    from .dashboard.portfolio import PortfolioError
    from .research.config import ConfigError
    from .sync.client import TraderError, TraderUnreachable
    from .sync.lab import SyncError
    return {c.__name__: c for c in (DataUnavailable, NotFound, PortfolioError, ConfigError, TraderError,
                                    TraderUnreachable, SyncError, ValueError, KeyError)}
