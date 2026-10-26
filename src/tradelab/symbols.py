"""The symbol policy (control/symbols.yaml): which symbols TradeLab trades and researches."""
from __future__ import annotations

from pathlib import Path

import yaml


def active_symbols(root: Path) -> set[str] | None:
    """The active symbols, or None when there is no policy (then every symbol in the strategy files counts)."""
    try:
        doc = yaml.safe_load((Path(root) / "control" / "symbols.yaml").read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        return None
    active = doc.get("active")
    return {str(s) for s in active} if isinstance(active, list) and active else None


def is_active(symbol: str, active: set[str] | None) -> bool:
    return active is None or symbol in active


# ---------------- the trading day (I-003, tools audit A-06/A-18) ----------------
# FX, metals, index and energy CFDs close their day at 17:00 New York (the broker's server midnight), and
# the week opens on Sunday at 17:00 New York; crypto trades around the clock and uses the UTC day.
DEFAULT_DAY = ("17:00", "America/New_York")
UTC_DAY = ("00:00", "UTC")
UTC_DAY_SYMBOLS = {"BTCUSD", "ETHUSD", "XRPUSD", "SOLUSD", "XMRUSD"}


_SYMBOLS_DOC: dict[str, tuple[int, dict]] = {}


def _symbols_doc(p: Path) -> dict:
    """control/symbols.yaml, read again only when it changed (every bar load asks: 2026-10-06, 1 s a backtest)."""
    stamp = p.stat().st_mtime_ns
    hit = _SYMBOLS_DOC.get(str(p))
    if hit is None or hit[0] != stamp:
        hit = (stamp, yaml.safe_load(p.read_text(encoding="utf-8")) or {})
        _SYMBOLS_DOC[str(p)] = hit
    return hit[1]


def trading_day(symbol: str, root: Path | None = None) -> tuple[int, str]:
    """(minute of the day the trading day closes, its time zone) for `symbol`: `trading_day:` in
    control/symbols.yaml (per symbol, or `default`), else the built-in rule above."""
    close, tz = UTC_DAY if symbol in UTC_DAY_SYMBOLS else DEFAULT_DAY
    try:
        from .paths import repo_root
        doc = _symbols_doc(Path(root or repo_root()) / "control" / "symbols.yaml")
        cfg = doc.get("trading_day") or {}
        spec = cfg.get(symbol) or (cfg.get("default") if symbol not in UTC_DAY_SYMBOLS else None)
        if isinstance(spec, dict):
            close, tz = str(spec.get("close", close)), str(spec.get("timezone", tz))
    except (OSError, yaml.YAMLError):
        pass
    h, m = close.split(":")
    return int(h) * 60 + int(m), tz


# ---------------- the weekend cutoff (tools audit A-07, T-200) ----------------
# `flatten.before_weekend` without `flatten.at` closes on the last bar that closes by the symbol's cutoff on Friday
# (New York): 16:45, 15 minutes before the FX week ends, unless the symbol's week ends earlier. WEEK_CLOSE_NY holds
# those symbols' measured Friday close (minute of the day, New York; the median of results/DATA.md → "The Friday
# close and the weekend flatten", which names the symbols held over the weekend and the line to add here), one
# line each with its source; a symbol not listed keeps 16:45. Code, not config: the Trader and the backtest read it alike.
WEEKEND_NY = 16 * 60 + 45
WEEKEND_MARGIN = 15
WEEK_CLOSE_NY: dict[str, int] = {}


def weekend_cutoff(symbol: str) -> int:
    """The minute of Friday (New York) by which a `before_weekend` track has flattened: the earlier of 16:45 and
    the symbol's measured Friday close minus 15 minutes."""
    close = WEEK_CLOSE_NY.get(symbol)
    return WEEKEND_NY if close is None else min(WEEKEND_NY, close - WEEKEND_MARGIN)
