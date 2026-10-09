"""The cost model (config/costs.yaml): spread, commission and slippage per symbol, in price units.

One model for the backtester and the Trader (decided 2026-09-29): a backtest pays the same costs the
Trader is expected to pay, and the Trader's recorded spreads show whether the estimates hold.
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import yaml


class NoCosts(KeyError):
    """The symbol has no line in config/costs.yaml: a backtest without costs would flatter it, so it refuses."""


@dataclass(frozen=True)
class Costs:
    symbol: str
    spread: float          # ask - bid
    commission: float      # round trip, per unit traded
    slippage: float        # a stop or stop entry fills this much worse
    market_slip: float = 0.5   # the share of `slippage` a market order pays (T-75: stops slip, markets half, limits none)

    def round_trip(self) -> float:
        """Everything a trade that enters at market and leaves on its stop pays, in price units."""
        return self.spread + self.commission + (self.market_slip + 1.0) * self.slippage


@lru_cache(maxsize=8)
def _load(path: str, mtime: float) -> dict[str, Costs]:
    doc = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    out = {}
    share = float(doc.get("market_slippage", 0.5))
    for sym, v in (doc.get("symbols") or {}).items():
        out[str(sym)] = Costs(str(sym), float(v.get("spread", 0)), float(v.get("commission", 0)), float(v.get("slippage", 0)),
                              float(v.get("market_slippage", share)))
    return out


def load_costs(root: Path | None = None) -> dict[str, Costs]:
    from ..paths import repo_root
    p = Path(root or repo_root()) / "config" / "costs.yaml"
    if not p.exists():
        return {}
    return _load(str(p), p.stat().st_mtime)


def costs_for(symbol: str, root: Path | None = None) -> Costs:
    got = load_costs(root).get(symbol)
    if got is None:
        raise NoCosts(f"{symbol} has no costs in config/costs.yaml")
    return got
