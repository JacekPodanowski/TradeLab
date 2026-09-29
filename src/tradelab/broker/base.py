"""L1 broker interface: what the rest of TradeLab may ask a broker, whichever broker it is.

Everything above L1 speaks *logical* symbols (EURUSD, NAS100 ...) and lots; each adapter maps them
to the broker's own names and units using the broker profile (config/brokers/<name>.yaml).
All times are timezone-aware UTC. Prices are plain floats in the symbol's quote currency.
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Literal

Side = Literal["buy", "sell"]
OrderKind = Literal["market", "limit", "stop"]
TIMEFRAMES = ("M1", "M5", "M15", "M30", "H1", "H4", "D1")
TF_MINUTES = {"M1": 1, "M5": 5, "M15": 15, "M30": 30, "H1": 60, "H4": 240, "D1": 1440}


class BrokerError(RuntimeError):
    """Anything that went wrong talking to the broker. `code` is the broker's own error code."""

    def __init__(self, message: str, code: str | None = None):
        super().__init__(message if not code else f"{code}: {message}")
        self.code = code


class NotConfigured(BrokerError):
    """Credentials for this broker are missing in .env."""


class SymbolUnavailable(BrokerError):
    """The logical symbol is not offered (or not tradable) at this broker."""


@dataclass(frozen=True)
class Account:
    broker: str                     # profile name, e.g. "icmarkets"
    account_id: str                 # the broker's id for API calls
    login: str                      # the number the user sees in the platform
    is_demo: bool
    hedging: bool                   # several positions per symbol allowed
    currency: str
    balance: float
    leverage: float | None = None
    trading_allowed: bool = True
    broker_title: str = ""
    equity: float | None = None     # balance + unrealised P/L, when the broker reports it


@dataclass(frozen=True)
class SymbolInfo:
    logical: str                    # EURUSD, NAS100 ...
    name: str                       # the broker's name (USTEC ...)
    symbol_id: str                  # the broker's id for API calls
    digits: int
    lot_size: float                 # units per 1.0 lot
    min_lots: float
    step_lots: float
    max_lots: float
    tradable: bool = True
    min_stop_points: int = 0        # minimum SL/TP distance in points (10^-digits), 0 = none

    @property
    def point(self) -> float:
        return 10 ** -self.digits

    def round_price(self, price: float) -> float:
        return round(price, self.digits)

    def round_lots(self, lots: float) -> float:
        """Round down to the lot step, clamped to [min_lots, max_lots]."""
        steps = int(round(lots / self.step_lots, 9))
        return round(min(max(steps * self.step_lots, self.min_lots), self.max_lots), 8)


@dataclass(frozen=True)
class Bar:
    time: datetime                  # bar OPEN time, UTC
    open: float
    high: float
    low: float
    close: float
    volume: float = 0.0             # tick volume


@dataclass(frozen=True)
class Quote:
    logical: str
    bid: float
    ask: float
    time: datetime

    @property
    def spread(self) -> float:
        return self.ask - self.bid


@dataclass(frozen=True)
class Position:
    position_id: str
    logical: str
    side: Side
    lots: float
    open_price: float
    open_time: datetime
    sl: float | None
    tp: float | None
    label: str = ""                 # TradeLab tag: strategy@version|track (the bot's "magic number")
    comment: str = ""
    swap: float = 0.0
    commission: float = 0.0


@dataclass(frozen=True)
class PendingOrder:
    order_id: str
    logical: str
    side: Side
    kind: OrderKind
    lots: float
    price: float
    sl: float | None
    tp: float | None
    label: str = ""
    comment: str = ""
    expires: datetime | None = None


@dataclass(frozen=True)
class Deal:
    deal_id: str
    order_id: str
    position_id: str
    logical: str | None             # None when the broker symbol isn't in our profile
    side: Side
    lots: float
    price: float
    time: datetime
    closing: bool                   # True = this deal (partly) closed a position
    profit: float = 0.0             # realised gross profit of a closing deal, account currency
    commission: float = 0.0
    swap: float = 0.0


@dataclass
class OrderRequest:
    logical: str
    side: Side
    lots: float
    kind: OrderKind = "market"
    price: float | None = None      # limit/stop entry price; None for market
    sl: float | None = None         # absolute price. TradeLab never sends an order without one (TSF E_NO_SL),
    tp: float | None = None         #   but the interface allows it so tests can check broker validation
    label: str = ""
    comment: str = ""
    expires: datetime | None = None
    client_id: str = ""             # idempotency key; adapters pass it to the broker when supported


@dataclass(frozen=True)
class OrderResult:
    ok: bool
    order_id: str | None = None
    position_id: str | None = None
    price: float | None = None      # fill price (market) or accepted price (pending)
    sl: float | None = None         # the SL/TP the broker actually holds after the request
    tp: float | None = None
    code: str | None = None         # broker error code when not ok; STOPS_MISSING on a fill whose requested SL/TP
                                    # the broker still doesn't hold a moment later (the executor must react)
    message: str = ""
    latency_ms: float | None = None
    raw: dict = field(default_factory=dict, repr=False, compare=False)


class Broker(ABC):
    """One connection to one broker account. Use as `async with open_broker() as broker: ...`."""

    name: str = ""                  # profile name

    async def __aenter__(self) -> "Broker":
        await self.connect()
        return self

    async def __aexit__(self, *exc) -> None:
        await self.close()

    # ---------------- session ----------------
    @abstractmethod
    async def connect(self) -> None: ...

    @abstractmethod
    async def close(self) -> None: ...

    @abstractmethod
    async def account(self) -> Account: ...

    # ---------------- market data ----------------
    @abstractmethod
    async def symbol(self, logical: str) -> SymbolInfo:
        """Resolve a logical symbol. Raises SymbolUnavailable if the profile marks it unavailable or the broker lacks it."""

    @abstractmethod
    async def broker_symbols(self) -> list[str]:
        """Every symbol name the broker offers on this account (for checking the profile)."""

    @abstractmethod
    async def bars(self, logical: str, timeframe: str, start: datetime, end: datetime | None = None) -> list[Bar]:
        """Closed bars whose open time is in [start, end), oldest first."""

    @abstractmethod
    async def last_bars(self, logical: str, timeframe: str, count: int) -> list[Bar]:
        """The last `count` CLOSED bars, oldest first."""

    @abstractmethod
    async def quote(self, logical: str) -> Quote: ...

    # ---------------- trading ----------------
    @abstractmethod
    async def positions(self) -> list[Position]: ...

    @abstractmethod
    async def orders(self) -> list[PendingOrder]: ...

    @abstractmethod
    async def place(self, request: OrderRequest) -> OrderResult: ...

    @abstractmethod
    async def modify_position(self, position_id: str, sl: float | None = None, tp: float | None = None) -> OrderResult:
        """Set the SL/TP of an open position (None keeps the current value)."""

    @abstractmethod
    async def close_position(self, position_id: str, lots: float | None = None) -> OrderResult:
        """Close a position fully (lots=None) or partly."""

    @abstractmethod
    async def cancel_order(self, order_id: str) -> OrderResult: ...

    @abstractmethod
    async def deals(self, start: datetime, end: datetime | None = None) -> list[Deal]: ...

    @abstractmethod
    async def deals_for_position(self, position_id: str) -> list[Deal]:
        """Every deal of one position, oldest first. Reconcile with this, not with a time window: a window in the
        wrong clock misses exits (the partner project's finding #6)."""
