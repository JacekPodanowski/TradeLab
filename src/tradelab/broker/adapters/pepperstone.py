"""Pepperstone = the shared cTrader adapter with Pepperstone's profile (config/brokers/pepperstone.yaml)."""
from pathlib import Path

from ..ctrader.adapter import CTraderBroker
from ..profiles import BrokerProfile


def create(profile: BrokerProfile, data_dir: Path) -> CTraderBroker:
    return CTraderBroker(profile, data_dir)
