"""The costs beyond the spread, commission and slippage (tools audit A-24), from config/costs.yaml's extra keys:

    swap:    {long: -0.00007, short: 0.0, triple: wed}   per symbol: price units per unit held over one rollover
                                                        (negative = a cost); `triple` = the rollover that
                                                        charges three nights (wed for FX and metals, fri for
                                                        indices and oil, none for crypto, which rolls daily)
    spread_by_hour: {timezone: America/New_York, factors: {17: 4.0, 18: 1.5}}
                                                        top level (every symbol) or per symbol (overrides it):
                                                        the spread x factor for bars that open in that local
                                                        hour; the 17:00 New York rollover is the widest

The rollover is the symbol's trading-day close (src/tradelab/symbols.py: 17:00 New York; UTC midnight for
crypto). A position pays one rollover per trading-day close it is held across, the `triple` one three times.
The backtester only: the Trader pays what the broker charges and records it on every deal.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from functools import lru_cache
from pathlib import Path
from zoneinfo import ZoneInfo

import yaml

UTC = timezone.utc
TRIPLE = {"mon": 0, "tue": 1, "wed": 2, "thu": 3, "fri": 4, "sat": 5, "sun": 6}


@dataclass(frozen=True)
class Extra:
    swap_long: float = 0.0
    swap_short: float = 0.0
    triple: str = "none"
    hour_tz: str = "America/New_York"
    hour_factors: dict = field(default_factory=dict)       # {local hour: spread factor}

    def as_state(self) -> dict:
        return {"swap_long": self.swap_long, "swap_short": self.swap_short, "triple": self.triple,
                "hour_tz": self.hour_tz, "hour_factors": {str(k): v for k, v in self.hour_factors.items()}}

    @classmethod
    def from_state(cls, d: dict | None) -> "Extra":
        d = d or {}
        return cls(float(d.get("swap_long", 0.0)), float(d.get("swap_short", 0.0)), str(d.get("triple", "none")),
                   str(d.get("hour_tz", "America/New_York")), {int(k): float(v) for k, v in (d.get("hour_factors") or {}).items()})


NONE = Extra()


@lru_cache(maxsize=8)
def _load(path: str, mtime: float) -> dict:
    return yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}


def extra_for(symbol: str, root: Path | None = None) -> Extra:
    from ..paths import repo_root
    p = Path(root or repo_root()) / "config" / "costs.yaml"
    if not p.exists():
        return NONE
    doc = _load(str(p), p.stat().st_mtime)
    line = (doc.get("symbols") or {}).get(symbol) or {}
    sw = line.get("swap") or {}
    hours = line.get("spread_by_hour", doc.get("spread_by_hour")) or {}
    return Extra(float(sw.get("long", 0.0)), float(sw.get("short", 0.0)), str(sw.get("triple", "none")).lower(),
                 str(hours.get("timezone", "America/New_York")), {int(k): float(v) for k, v in (hours.get("factors") or {}).items()})


@lru_cache(maxsize=65536)
def _hour(t: int, tz: str) -> int:
    return datetime.fromtimestamp(t, UTC).astimezone(ZoneInfo(tz)).hour


def spread_factor(e: Extra, t: float) -> float:
    """The spread factor for a bar opening at `t` (unix seconds)."""
    if not e.hour_factors:
        return 1.0
    return e.hour_factors.get(_hour(int(t) // 60 * 60, e.hour_tz), 1.0)


def nights(t0: float, t1: float, day: tuple[int, str], triple: str) -> int:
    """Rollovers charged for holding from `t0` to `t1`: every trading-day close in (t0, t1] (never on a Saturday
    or Sunday unless the symbol trades then: crypto), the `triple` weekday's close three times."""
    if t1 <= t0:
        return 0
    close, tz = day
    z = ZoneInfo(tz)
    a = datetime.fromtimestamp(t0, UTC).astimezone(z)
    d = a.replace(hour=0, minute=0, second=0, microsecond=0)
    crypto = triple == "none"
    n = 0
    while True:
        roll = (d + timedelta(minutes=close)).replace(tzinfo=None)
        roll_t = datetime(roll.year, roll.month, roll.day, roll.hour, roll.minute, tzinfo=z).timestamp()
        if roll_t > t1:
            return n
        if roll_t > t0 and (crypto or d.weekday() < 5):
            n += 3 if TRIPLE.get(triple) == d.weekday() else 1
        d = (d + timedelta(days=1)).replace(hour=0, minute=0)


def carry(e: Extra, side: str, t0: float, t1: float, day: tuple[int, str]) -> float:
    """The swap paid (negative) or earned over the holding, in price units per unit."""
    k = nights(t0, t1, day, e.triple)
    return k * (e.swap_long if side == "long" else e.swap_short) if k else 0.0
