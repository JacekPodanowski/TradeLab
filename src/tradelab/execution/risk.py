"""Risk sizing and the safety limits (docs/ARCHITECTURE.md §6).

Sizing: the same money risk on every trade (control/bot.yaml risk.per_trade, fixed_money), rounded DOWN to
the broker's lot step, so a trade never risks more than planned. The actual risk after rounding is what
R is measured against. A stop so wide that even the minimum lot risks more than the per-trade cap is
refused (MIN_LOT_TOO_RISKY), never sized up.

Safety (control/safety.yaml, owner only): bug catchers, set so normal research losses never trip them.
`check()` returns the first limit a new order would break, or None.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path

import yaml

from ..broker.base import SymbolInfo

ACCOUNT_CCY = "USD"
FX = {"USD", "EUR", "GBP", "JPY", "CHF", "CAD", "AUD", "NZD"}


def quote_currency(symbol: str) -> str:
    """The currency a symbol's price is in: the last three letters of an FX pair, else USD (gold, oil, indices,
    crypto against USD, as traded here)."""
    if len(symbol) == 6 and symbol[:3] in FX and symbol[3:] in FX:
        return symbol[3:]
    if symbol.endswith("USD"):
        return "USD"
    return ACCOUNT_CCY


def conversion_pair(quote_ccy: str, account: str = ACCOUNT_CCY) -> tuple[str, bool] | None:
    """(pair, invert) that turns one unit of `quote_ccy` into `account`: USDJPY inverted for JPY. None = same currency."""
    if quote_ccy == account:
        return None
    if quote_ccy in ("EUR", "GBP", "AUD", "NZD"):
        return f"{quote_ccy}{account}", False
    return f"{account}{quote_ccy}", True


@dataclass(frozen=True)
class Size:
    lots: float
    risk: float            # money at risk after rounding (account currency)
    code: str = ""         # why no size: MIN_LOT_TOO_RISKY, BAD_STOP


def size(risk_money: float, entry: float, sl: float, info: SymbolInfo, to_account: float = 1.0,
         max_risk: float | None = None) -> Size:
    """Lots for `risk_money` with the stop at `sl`. `to_account` = account currency per unit of quote currency."""
    dist = abs(entry - sl)
    per_lot = dist * info.lot_size * to_account                  # money lost per lot if the stop is hit
    if not dist > 0 or not per_lot > 0 or not math.isfinite(per_lot):
        return Size(0.0, 0.0, "BAD_STOP")
    steps = math.floor(round(risk_money / per_lot / info.step_lots, 9))
    lots = round(min(steps * info.step_lots, info.max_lots), 8)
    if lots < info.min_lots:
        lots = info.min_lots
        cap = max_risk if max_risk is not None else risk_money * 1.5
        if lots * per_lot > cap:
            return Size(0.0, lots * per_lot, "MIN_LOT_TOO_RISKY")
    return Size(lots, lots * per_lot)


@dataclass(frozen=True)
class Safety:
    max_open_risk_pct: float = 10
    kill_drawdown_pct: float = 20
    daily_loss_pause_pct: float = 3
    max_positions_total: int = 400
    max_risk_per_trade_pct: float = 0.05
    max_lots_per_order: float = 20

    @classmethod
    def load(cls, path: Path) -> "Safety":
        try:
            doc = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
        except OSError:
            doc = {}
        return cls(**{k: type(getattr(cls, k))(doc[k]) for k in cls.__dataclass_fields__ if doc.get(k) is not None})


@dataclass(frozen=True)
class Book:
    """The account as the safety check sees it."""
    equity: float
    peak_equity: float
    day_start_equity: float
    open_risk: float        # money at risk in open positions (stops still on the loss side)
    positions: int


def check(s: Safety, book: Book, risk: float, lots: float) -> str | None:
    """The first safety limit a new order of `lots` risking `risk` would break (a code), or None."""
    eq = book.equity
    if not eq > 0:
        return "NO_EQUITY"
    if book.peak_equity > 0 and (book.peak_equity - eq) / book.peak_equity * 100 >= s.kill_drawdown_pct:
        return "KILL_DRAWDOWN"
    if book.day_start_equity > 0 and (book.day_start_equity - eq) / book.day_start_equity * 100 >= s.daily_loss_pause_pct:
        return "DAILY_LOSS_PAUSE"
    if book.positions + 1 > s.max_positions_total:
        return "MAX_POSITIONS"
    if risk / eq * 100 > s.max_risk_per_trade_pct:
        return "MAX_RISK_PER_TRADE"
    if lots > s.max_lots_per_order:
        return "MAX_LOTS"
    if (book.open_risk + risk) / eq * 100 > s.max_open_risk_pct:
        return "MAX_OPEN_RISK"
    return None
