"""open_broker(): the one way the rest of TradeLab gets a Broker. The main broker is BROKER in .env,
the backup BROKER_BACKUP; adapters live in tradelab.broker.adapters.<profile adapter>."""
from __future__ import annotations

import importlib
import os
from dataclasses import replace
from pathlib import Path
from typing import Mapping

from ..paths import data_dir as default_data_dir
from .base import Broker, NotConfigured
from .profiles import BrokerProfile, load_profile


def broker_name(backup: bool = False, env: Mapping[str, str] | None = None) -> str:
    env = os.environ if env is None else env
    key = "BROKER_BACKUP" if backup else "BROKER"
    name = env.get(key, "").strip()
    if not name:
        raise NotConfigured(f"{key} is not set in .env")
    return name


def create_broker(profile: BrokerProfile, data: Path | None = None) -> Broker:
    try:
        module = importlib.import_module(f"tradelab.broker.adapters.{profile.adapter}")
    except ModuleNotFoundError as e:
        raise NotConfigured(f"{profile.name}: no adapter {profile.adapter!r} in tradelab/broker/adapters") from e
    return module.create(profile, data or default_data_dir())


def open_broker(name: str | None = None, *, backup: bool = False, root: Path | None = None,
                env: Mapping[str, str] | None = None, data: Path | None = None,
                need_account: bool = True) -> Broker:
    """A not-yet-connected Broker; use `async with open_broker() as b:`. need_account=False
    (listing the accounts) ignores <PREFIX>_ACCOUNT_ID, so a wrong ID can't block the command that finds the right one."""
    profile = load_profile(name or broker_name(backup, env), root, env).require(need_account)
    if not need_account:
        profile = replace(profile, account_id="")
    return create_broker(profile, data)
