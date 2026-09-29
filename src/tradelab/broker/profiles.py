"""Broker profiles: config/brokers/<name>.yaml (symbols, adapter) + that broker's block in .env.

A cTrader ID holds the accounts of every cTrader broker, so the app keys and tokens are shared
(CTRADER_*). A broker under a different cTrader ID may override them with <PREFIX>_CTRADER_*.
Each broker adds only its account: <PREFIX>_ACCOUNT_ID and <PREFIX>_ENV (demo | live).
"""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Mapping

import yaml

from ..paths import repo_root
from .base import NotConfigured

CRED_KEYS = ("CLIENT_ID", "CLIENT_SECRET", "ACCESS_TOKEN", "REFRESH_TOKEN")


@dataclass(frozen=True)
class Credentials:
    client_id: str = ""
    client_secret: str = ""
    access_token: str = ""
    refresh_token: str = ""
    source: str = "CTRADER"              # env prefix the values came from

    @property
    def complete(self) -> bool:
        return all((self.client_id, self.client_secret, self.access_token, self.refresh_token))


@dataclass(frozen=True)
class BrokerProfile:
    name: str                            # file name, e.g. icmarkets
    title: str
    adapter: str
    platform: str
    env_prefix: str
    account_mode: str
    symbols: dict = field(default_factory=dict)         # logical -> broker name
    unavailable: dict = field(default_factory=dict)     # logical -> reason
    account_id: str = ""
    env: str = "demo"
    credentials: Credentials = Credentials()

    @property
    def is_demo(self) -> bool:
        return self.env != "live"

    def missing(self, need_account: bool = True) -> list[str]:
        """The .env variables still empty for this broker."""
        c = self.credentials
        out = [f"{c.source}_{k}" for k, v in zip(CRED_KEYS, (c.client_id, c.client_secret, c.access_token, c.refresh_token)) if not v]
        if need_account and not self.account_id:
            out.append(f"{self.env_prefix}_ACCOUNT_ID")
        return out

    @property
    def configured(self) -> bool:
        return not self.missing()

    def require(self, need_account: bool = True) -> "BrokerProfile":
        if missing := self.missing(need_account):
            raise NotConfigured(f"{self.name}: fill in .env: {', '.join(missing)} (see docs/BROKER_SETUP.md)")
        return self

    def logical_for(self, broker_symbol: str) -> str | None:
        for logical, name in self.symbols.items():
            if name == broker_symbol:
                return logical
        return None


def profiles_dir(root: Path | None = None) -> Path:
    return (root or repo_root()) / "config" / "brokers"


def list_profiles(root: Path | None = None) -> list[str]:
    return sorted(p.stem for p in profiles_dir(root).glob("*.yaml"))


def _credentials(prefix: str, env: Mapping[str, str]) -> Credentials:
    own = {k: env.get(f"{prefix}_CTRADER_{k}", "").strip() for k in CRED_KEYS}
    if any(own.values()):
        return Credentials(*(own[k] for k in CRED_KEYS), source=f"{prefix}_CTRADER")
    return Credentials(*(env.get(f"CTRADER_{k}", "").strip() for k in CRED_KEYS), source="CTRADER")


def load_profile(name: str, root: Path | None = None, env: Mapping[str, str] | None = None,
                 profile_file: Path | None = None) -> BrokerProfile:
    env = os.environ if env is None else env
    path = profile_file or profiles_dir(root) / f"{name}.yaml"
    if not path.exists():
        raise NotConfigured(f"unknown broker {name!r}: no {path} (known: {', '.join(list_profiles(root)) or 'none'})")
    cfg = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    prefix = cfg.get("env_prefix") or name.upper()
    mode = env.get(f"{prefix}_ENV", "demo").strip().lower() or "demo"
    if mode not in {"demo", "live"}:
        raise NotConfigured(f"{prefix}_ENV must be demo or live, not {mode!r}")
    return BrokerProfile(
        name=name, title=cfg.get("broker", name), adapter=cfg.get("adapter", name), platform=cfg.get("platform", ""),
        env_prefix=prefix, account_mode=cfg.get("account_mode", "hedging"),
        symbols=dict(cfg.get("symbols") or {}), unavailable=dict(cfg.get("unavailable") or {}),
        account_id=env.get(f"{prefix}_ACCOUNT_ID", "").strip(), env=mode, credentials=_credentials(prefix, env),
    )
