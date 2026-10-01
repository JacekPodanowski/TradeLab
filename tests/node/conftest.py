"""Live pieces for the Trader <-> Lab tests: a fake cTrader server and real Trader API servers (uvicorn),
each in its own thread, so the Lab talks to them over real HTTP exactly as in production."""
import asyncio
import os
import socket
import threading
import time
import urllib.request
from pathlib import Path

import pytest
import uvicorn

from tradelab.broker.ctrader import fake_server as F
from tradelab.node.api import build
from tradelab.node.settings import TraderSettings
from tradelab.sync.lab import Lab
from tradelab.sync.labdb import LabDB

ROOT = Path(__file__).resolve().parents[2]
TOKEN = "test-token-0123456789abcdef"


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class FakeBrokerThread:
    def __init__(self):
        self.server = F.FakeCTraderServer()
        self.loop = asyncio.new_event_loop()
        self.url = None
        ready = threading.Event()

        def run():
            asyncio.set_event_loop(self.loop)
            self.url = self.loop.run_until_complete(self.server.start())
            ready.set()
            self.loop.run_forever()
        self.thread = threading.Thread(target=run, daemon=True)
        self.thread.start()
        ready.wait(10)

    def call(self, coro):
        """Run a coroutine on the fake server's loop (to inspect or change its state)."""
        return asyncio.run_coroutine_threadsafe(coro, self.loop).result(10)

    def stop(self):
        self.call(self.server.stop())
        self.loop.call_soon_threadsafe(self.loop.stop)


class TraderThread:
    def __init__(self, data: Path, node: str, start_mode: str = "trading", keep_days: float = 0.0, broker: str = "icmarkets"):
        self.port = free_port()
        self.url = f"http://127.0.0.1:{self.port}"
        # disk_warn_pct 101: the flag must not depend on the test machine's own disk (CI runners are nearly full)
        self.settings = TraderSettings(token=TOKEN, node=node, root=ROOT, data=data, broker=broker, start_mode=start_mode,
                                       disk_warn_pct=101.0,
                                       keep_days=keep_days, heartbeat_s=0.2, poll_s=0.3)
        self.app, self.runtime, self.store = build(self.settings)
        self.server = uvicorn.Server(uvicorn.Config(self.app, host="127.0.0.1", port=self.port, log_level="warning"))
        self.thread = threading.Thread(target=self.server.run, daemon=True)
        self.thread.start()
        for _ in range(100):
            try:
                urllib.request.urlopen(self.url + "/healthz", timeout=1)
                break
            except OSError:
                time.sleep(0.05)

    def wait(self, pred, timeout=10.0):
        end = time.time() + timeout
        while time.time() < end:
            if pred():
                return True
            time.sleep(0.05)
        raise AssertionError("condition not reached in time")

    def stop(self):
        self.server.should_exit = True
        self.thread.join(10)
        self.store.close()


@pytest.fixture
def broker(monkeypatch):
    fb = FakeBrokerThread()
    for k, v in {"CTRADER_CLIENT_ID": F.CLIENT_ID, "CTRADER_CLIENT_SECRET": F.CLIENT_SECRET,
                 "CTRADER_ACCESS_TOKEN": F.ACCESS, "CTRADER_REFRESH_TOKEN": F.REFRESH, "ICMARKETS_ACCOUNT_ID": "1001",
                 "CTRADER_URL": fb.url}.items():
        monkeypatch.setenv(k, v)
    yield fb
    fb.stop()


@pytest.fixture
def traders(tmp_path, broker):
    made = []

    def make(node="vps1", **kw):
        t = TraderThread(tmp_path / f"trader-{node}", node, **kw)
        made.append(t)
        return t
    yield make
    for t in made:
        t.stop()


@pytest.fixture
def lab(tmp_path):
    def make(primary, backup=None, **env):
        e = {"TRADER_URL": primary.url, "TRADER_TOKEN": TOKEN, **env}
        if backup:
            e["TRADER_BACKUP_URL"] = backup.url
        return Lab(root=ROOT, data=tmp_path / "lab", env=e, db=LabDB(f"sqlite:///{(tmp_path / 'lab.db').as_posix()}"))
    return make


def market_order(fb: FakeBrokerThread, account: int = 1001, label: str = "tl:vps1:test", side: int = 1):
    """Open a position directly on the fake broker (as if a Trader had traded)."""
    srv = fb.server
    acc = srv.accounts[account]
    pid = next(srv.ids)
    now = time.time()
    bid, ask = F.quote("EURUSD", now)
    pos = {"positionId": pid, "tradeData": {"symbolId": 1, "volume": 100_000, "tradeSide": side, "openTimestamp": int(now * 1000),
                                            "label": label}, "positionStatus": 1, "swap": 0, "price": ask, "moneyDigits": 2}
    acc.positions[pid] = pos
    acc.deals.append({"dealId": next(srv.ids), "orderId": next(srv.ids), "positionId": pid, "volume": 100_000,
                      "filledVolume": 100_000, "symbolId": 1, "createTimestamp": int(now * 1000),
                      "executionTimestamp": int(now * 1000), "executionPrice": ask, "tradeSide": side, "dealStatus": 2,
                      "commission": 0, "moneyDigits": 2})
    return str(pid)


os.environ.setdefault("TZ", "UTC")
