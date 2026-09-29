"""Trader settings from the environment: the same .env as the Lab (on a VPS, a copy of it next to compose.yml)."""
from __future__ import annotations

import os
import socket
from dataclasses import dataclass
from pathlib import Path

from ..paths import data_dir, repo_root

MIN_TOKEN = 16


@dataclass
class TraderSettings:
    token: str
    node: str = "pc"
    root: Path = Path(".")
    data: Path = Path("data")
    broker: str = ""                 # profile name (BROKER); empty = no broker yet
    start_mode: str = "trading"      # trading | standby (a failover Trader on the PC waits in standby)
    keep_days: float = 2.0           # rows kept after the Lab acknowledged them (daily-loss limits need them)
    disk_warn_pct: float = 80.0
    heartbeat_s: float = 10.0
    poll_s: float = 30.0

    def __post_init__(self):
        if self.start_mode not in {"trading", "standby"}:
            raise ValueError(f"TRADER_START_MODE must be trading or standby, not {self.start_mode!r}")

    @classmethod
    def from_env(cls) -> "TraderSettings":
        return cls(
            token=os.environ.get("TRADER_TOKEN", "").strip(),
            node=os.environ.get("TRADER_NODE_NAME", "").strip() or socket.gethostname().split(".")[0].lower(),
            root=repo_root(), data=data_dir() / "trader" if not os.environ.get("TRADELAB_DATA") else data_dir(),
            broker=os.environ.get("BROKER", "").strip(),
            start_mode=os.environ.get("TRADER_START_MODE", "trading").strip().lower() or "trading",
            keep_days=float(os.environ.get("TRADER_KEEP_DAYS", "2")),
            disk_warn_pct=float(os.environ.get("TRADER_DISK_WARN_PCT", "80")),
        )

    def problem(self) -> str | None:
        """Why the Trader must not start, or None."""
        if len(self.token) < MIN_TOKEN:
            return (f"TRADER_TOKEN must be at least {MIN_TOKEN} characters "
                    '(make one: python -c "import secrets; print(secrets.token_urlsafe(32))")')
        return None
