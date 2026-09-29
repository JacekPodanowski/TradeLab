"""Read-only: the connection, the account and its settings."""
import time

import pytest

pytestmark = pytest.mark.live


def test_account_is_a_usable_hedging_demo(live):
    async def s(b):
        acc = await b.account()
        assert acc.is_demo
        assert acc.hedging, "netting account: variants on the same symbol would merge. Open a HEDGING demo."
        assert acc.trading_allowed
        assert acc.currency == "USD", f"account currency {acc.currency}: results assume USD"
        assert acc.balance > 0
    live(s)


def test_latency_is_reasonable(live):
    async def s(b):
        t0 = time.monotonic()
        await b.account()
        assert (time.monotonic() - t0) * 1000 < 1500
    live(s)
